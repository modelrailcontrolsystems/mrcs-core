"""
Created on 29 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

Specifies the behaviour of the telemetry node and telemetry handler

{
    "detection_speed_limit": 25.0,
    "transit_tolerance": 0.1,
    "perform_corrections": true,
    "reporting_interval": 1000
}
"""

from collections import OrderedDict
from typing import Any, Self

from mrcs_core.data.json import PersistentJSONable


# --------------------------------------------------------------------------------------------------------------------

class TelemetryConf(PersistentJSONable):
    """
    specifies the behaviour of the telemetry node and telemetry handler
    """

    DEFAULT_DETECTION_SPEED_LIMIT = 25.0  # Kph
    DEFAULT_TRANSIT_TOLLERANCE = 0.100  # metres
    DEFAULT_PERFORM_CORRECTIONS = True
    DEFAULT_REPORTING_INTERVAL = 1000  # milliseconds

    # ----------------------------------------------------------------------------------------------------------------

    __FILENAME = "telemetry_conf.json"


    @classmethod
    def persistence_location(cls):
        return cls.conf_dir(), cls.__FILENAME


    # ----------------------------------------------------------------------------------------------------------------

    @classmethod
    def construct_from_jdict(cls, jdict) -> Self:
        if jdict is None:
            return cls.default()

        detection_speed_limit = float(jdict.get('detection_speed_limit'))  # world Kph
        transit_tolerance = float(jdict.get('transit_tolerance'))  # metres
        perform_corrections = bool(jdict.get('perform_corrections'))
        reporting_interval = int(jdict.get('reporting_interval'))  # milliseconds

        return cls(detection_speed_limit, transit_tolerance, perform_corrections, reporting_interval)


    @classmethod
    def default(cls) -> Self:
        return cls(cls.DEFAULT_DETECTION_SPEED_LIMIT, cls.DEFAULT_TRANSIT_TOLLERANCE,
                   cls.DEFAULT_PERFORM_CORRECTIONS, cls.DEFAULT_REPORTING_INTERVAL)


    # ----------------------------------------------------------------------------------------------------------------

    def __init__(self, detection_speed_limit: float, transit_tolerance: float, perform_corrections: bool,
                 reporting_interval: int):
        super().__init__()

        self.__detection_speed_limit = detection_speed_limit  # Kph
        self.__transit_tolerance = transit_tolerance  # metres
        self.__perform_corrections = perform_corrections
        self.__reporting_interval = reporting_interval  # milliseconds


    def __eq__(self, other: Any) -> bool:
        try:
            return (
                    self.detection_speed_limit == other.detection_speed_limit and
                    self.transit_tolerance == other.transit_tolerance and
                    self.perform_corrections == other.perform_corrections and
                    self.reporting_interval == other.reporting_interval)
        except (AttributeError, TypeError):
            return False


    # ----------------------------------------------------------------------------------------------------------------

    def as_json(self, **kwargs):
        jdict = OrderedDict()

        jdict['detection_speed_limit'] = self.detection_speed_limit
        jdict['transit_tolerance'] = self.transit_tolerance
        jdict['perform_corrections'] = self.perform_corrections
        jdict['reporting_interval'] = self.reporting_interval

        return jdict


    # ----------------------------------------------------------------------------------------------------------------

    @property
    def detection_speed_limit(self):
        return self.__detection_speed_limit


    @detection_speed_limit.setter
    def detection_speed_limit(self, detection_speed_limit: float):
        self.__detection_speed_limit = detection_speed_limit


    @property
    def transit_tolerance(self):
        return self.__transit_tolerance


    @transit_tolerance.setter
    def transit_tolerance(self, transit_tolerance: float):
        self.__transit_tolerance = transit_tolerance


    @property
    def perform_corrections(self):
        return self.__perform_corrections


    @perform_corrections.setter
    def perform_corrections(self, perform_corrections: bool):
        self.__perform_corrections = perform_corrections


    @property
    def reporting_interval(self):
        return self.__reporting_interval


    @reporting_interval.setter
    def reporting_interval(self, reporting_interval: int):
        self.__reporting_interval = reporting_interval


    # ----------------------------------------------------------------------------------------------------------------

    def __str__(self, *args, **kwargs):
        return (
            f'TelemetryConf:{{detection_speed_limit:{self.detection_speed_limit}, '
            f'transit_tolerance:{self.transit_tolerance}, perform_corrections:{self.perform_corrections}, '
            f'reporting_interval:{self.reporting_interval}}}')
