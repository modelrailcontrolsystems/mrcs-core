"""
Created on 18 Jun 2026

@author: Bruno Beloff (bbeloff@me.com)

A DCC motive power unit (MPU) decoder state

            Addr    CV28         CV29          CV135        CV136           Start    Avg     Max
Class 08    0x003   0000 0011   0000 1110      0000 0000    0001 1000        4        1       120
Class 60    0x004   0000 0011   0000 1110      0000 0000    0001 1000        4        1       100

{
  "type": "MPUDecoderReport",
  "addr": 4660,
  "received": 456,
  "errors": 789,
  "opts": 171,
  "speed": 90,
  "qos": 5,
  "rec": 123456.789
}
"""

from collections import OrderedDict
from typing import Any

from mrcs_core.data.json import JSONable


# --------------------------------------------------------------------------------------------------------------------

class MPUDecoderReport(JSONable):
    """
    A DCC motive power unit (MPU) decoder state
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> MPUDecoderReport:
        try:
            type_name = jdict.get('type')

            if type_name != cls.type_name():
                raise TypeError(f'required type:{cls.type_name()} got:{type_name}')

            mpu_address = int(jdict.get('addr'))
            receive_count = int(jdict.get('received'))
            error_count = int(jdict.get('errors'))
            opts = int(jdict.get('opts'))
            speed = int(jdict.get('speed'))
            qos = int(jdict.get('qos'))
            rec_time = float(jdict.get('rec'))

        except (TypeError, ValueError):
            raise ValueError(jdict)

        return cls(mpu_address, receive_count, error_count, opts, speed, qos, rec_time)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, mpu_address: int, receive_count: int, error_count: int, opts: int, speed: int, qos: int,
                 rec_time: float):
        self._mpu_address = mpu_address
        self._receive_count = receive_count
        self._error_count = error_count
        self._opts = opts
        self._speed = speed
        self._qos = qos
        self.__rec_time = round(rec_time, 3)


    def __eq__(self, other: Any):
        try:
            return (self.mpu_address == other.mpu_address and self.receive_count == other.receive_count and
                    self.error_count == other.error_count and self.opts == other.opts and
                    self.speed == other.speed and self.qos == other.qos)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        return self.mpu_address < other.mpu_address


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['type'] = self.type_name()

        jdict['addr'] = self.mpu_address
        jdict['received'] = self.receive_count
        jdict['errors'] = self.error_count
        jdict['opts'] = self.opts
        jdict['speed'] = self.speed
        jdict['qos'] = self.qos
        jdict['rec'] = self.rec_time

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def mpu_address(self):
        return self._mpu_address


    @property
    def receive_count(self):
        return self._receive_count


    @property
    def error_count(self):
        return self._error_count


    @property
    def opts(self):
        return self._opts


    @property
    def speed(self):
        return self._speed


    @property
    def qos(self):
        return self._qos


    @property
    def rec_time(self):
        return self.__rec_time


    @rec_time.setter
    def rec_time(self, rec_time):
        self.__rec_time = round(rec_time, 3)


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (f'{self.__class__.__name__}:{{mpu_address:{self.mpu_address}, receive_count:{self.receive_count}, '
                f'error_count:{self.error_count}, opts:0x{self.opts:02x}, speed:{self.speed}, qos:{self.qos}, '
                f'rec_time:{self.rec_time}}}')
