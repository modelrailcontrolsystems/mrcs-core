"""
Created on 4 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

A DCC motive power unit (MPU), as listed in an inventory

* dof - detection offset forwards - the distance ahead of the centre point at which the MPU is detected
when travelling forwards (may be negative)

* dor - detection offset reverse - the distance ahead of the centre point at which the MPU is detected
when travelling in reverse (may be negative)

{
    "label": "DB59",
    "addr": 5,
    "operator": "DB Schenker",
    "class": "59",
    "number": "59201",
    "manufacturer": "Revolution Trains",
    "scale": "N",
    "length": 145,
    "dof": 58,
    "dor": 58,
    "speed_curve": {
        "points": [
            {
                "ars": 4.0,
                "world_kph_speed": 6.4
            },
            {
                "ars": 77.0,
                "world_kph_speed": 119.6
            }
        ]
    },
    "cvs": [
        {
            "type": "NumericCV",
            "addr": "ACCELERATION",
            "value": 5
        },
        {
            "type": "NumericCV",
            "addr": "DECELERATION",
            "value": 9
        }
    ]
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import JSONable
from mrcs_core.data.scale import Scale
from mrcs_core.equipment.motive_power_unit.mpu_functions import MPUFunctions
from mrcs_core.equipment.motive_power_unit.mpu_status import MPUStatus
from mrcs_core.inventory.configuration_variable.cv_address import CVAddress
from mrcs_core.inventory.configuration_variable.cv_builder import CVBuilder
from mrcs_core.inventory.configuration_variable.types.cv import CV
from mrcs_core.inventory.configuration_variable.types.manufacturer_cv import ManufacturerCV
from mrcs_core.inventory.manufacturer.manufacturer import Manufacturer
from mrcs_core.inventory.motive_power_unit.speed_curve import SpeedCurve
from mrcs_core.navigation.navigation import Direction


# --------------------------------------------------------------------------------------------------------------------

class MPU(JSONable):
    """
    A DCC motive power unit (MPU), as listed in an inventory
    """


    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        try:
            label = jdict.get('label')
            address = int(jdict.get('addr'))

            operator = jdict.get('operator')
            mpu_class = jdict.get('class')
            number = jdict.get('number')
            manufacturer = jdict.get('manufacturer')

            scale = Scale[jdict.get('scale')]  # may raise KeyError
            length = int(jdict.get('length'))
            dof = int(jdict.get('dof'))
            dor = int(jdict.get('dor'))
            speed_curve = SpeedCurve.construct_from_jdict(jdict.get('speed_curve'))

            cvs = OrderedDict()
            for cv_jdict in jdict.get('cvs', []):
                cv = CVBuilder.construct_from_jdict(cv_jdict)
                if cv.address in cvs:
                    raise ValueError(f'duplicate cv address: {cv.address.name}')

                cvs[cv.address] = cv

        except (TypeError, ValueError):
            raise ValueError(jdict)

        return cls(label, address, operator, mpu_class, number, manufacturer, scale, length, dof, dor, speed_curve, cvs)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, label: str, address: int, operator: str, mpu_class: str, number: str, manufacturer: str,
                 scale: Scale, length: int, dof: int, dor: int, speed_curve: SpeedCurve | None,
                 cvs: OrderedDict[CVAddress, CV]):
        self.__label = label
        self.__address = address

        self.__operator = operator
        self.__mpu_class = mpu_class
        self.__number = number
        self.__manufacturer = manufacturer

        self.__scale = scale
        self.__length = length
        self.__dof = dof
        self.__dor = dor
        self.__speed_curve = speed_curve

        self.__cvs = cvs


    def __eq__(self, other: Any):
        try:
            return (self.label == other.label and self.address == other.address and self.operator == other.operator and
                    self.mpu_class == other.mpu_class and self.number == other.number and
                    self.manufacturer == other.manufacturer and self.scale == other.scale and
                    self.length == other.length and self.dof == other.dof and self.dor == other.dor and
                    self.speed_curve == other.speed_curve and self.cvs == other.cvs)
        except (AttributeError, TypeError):
            return False


    def __lt__(self, other: Any):
        if self.label < other.label:
            return True

        if self.label > other.label:
            return False

        return self.address < other.address


    # ----------------------------------------------------------------------------------------------------------------

    def mpu_status(self) -> MPUStatus:
        return MPUStatus(self.label, self.address, MPUFunctions([]), None, None, None,
                         Direction.UNKNOWN)


    def decoder(self) -> Manufacturer | None:
        cv = self.cv(CVAddress.MANUFACTURER_ID)

        if cv is None:
            return None

        if not isinstance(cv, ManufacturerCV):
            raise ValueError(f'mpu_decoder: the MANUFACTURER_ID CV is not a ManufacturerCV: {cv}')

        return cv.manufacturer


    def world_kph_speed(self, reported_speed: int) -> float | None:
        if self.speed_curve is None:
            return None

        # noinspection unresolved-references
        return self.speed_curve.world_kph_speed(reported_speed)


    def model_ms_speed(self, world_kph_speed: float):
        return self.scale.model_ms_speed(world_kph_speed)


    def detection_offset(self, direction: Direction) -> int:
        if direction == Direction.FORWARD:
            return -self.dof

        if direction == Direction.REVERSE:
            return -self.dor

        raise ValueError(f'cannot determine offset for direction {direction}')


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['label'] = self.label
        jdict['addr'] = self.address

        jdict['operator'] = self.operator
        jdict['class'] = self.mpu_class
        jdict['number'] = self.number
        jdict['manufacturer'] = self.manufacturer

        jdict['scale'] = self.scale
        jdict['length'] = self.length
        jdict['dof'] = self.dof
        jdict['dor'] = self.dor
        jdict['speed_curve'] = self.speed_curve

        jdict['cvs'] = self.cvs

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def label(self):
        return self.__label


    @property
    def address(self):
        return self.__address


    @property
    def operator(self):
        return self.__operator


    @property
    def mpu_class(self):
        return self.__mpu_class


    @property
    def number(self):
        return self.__number


    @property
    def manufacturer(self):
        return self.__manufacturer


    @property
    def scale(self):
        return self.__scale


    @property
    def length(self):
        return self.__length


    @property
    def dof(self):
        return self.__dof


    @property
    def dor(self):
        return self.__dor


    @property
    def speed_curve(self):
        return self.__speed_curve


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def cvs(self):
        return tuple(self.__cvs.values())


    def cv(self, address: CVAddress):
        try:
            return self.__cvs[address]
        except KeyError:
            return None


    def set_cvs(self, *cvs: CV):
        for cv in cvs:
            self.__cvs[cv.address] = cv


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        cvs = '[' + ', '.join(map(str, self.cvs)) + ']'

        return (f'MPU:{{label:{self.label}, address:{self.address}, operator:{self.operator}, '
                f'mpu_class:{self.mpu_class}, number:{self.number}, manufacturer:{self.manufacturer}, '
                f'scale:{self.scale}, length:{self.length}, dof:{self.dof}, dor:{self.dor}, '
                f'speed_curve:{self.speed_curve}, cvs:{cvs}}}')
