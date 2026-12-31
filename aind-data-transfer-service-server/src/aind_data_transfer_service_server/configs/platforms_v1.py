"""Platforms. We can remove this once aind-data-schema is adopted 100%."""

from typing import Literal, Optional, Union

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import Annotated


class _PlatformModel(BaseModel):
    """Base model for platform."""

    model_config = ConfigDict(frozen=True)
    name: str
    abbreviation: str


class _BehaviorPlatform(_PlatformModel):
    """Model behavior."""

    name: Literal["Behavior platform"] = "Behavior platform"
    abbreviation: Literal["behavior"] = "behavior"


class _ConfocalPlatform(_PlatformModel):
    """Model confocal."""

    name: Literal["Confocal microscopy platform"] = "Confocal microscopy platform"
    abbreviation: Literal["confocal"] = "confocal"


class _EcephysPlatform(_PlatformModel):
    """Model ecephys."""

    name: Literal["Electrophysiology platform"] = "Electrophysiology platform"
    abbreviation: Literal["ecephys"] = "ecephys"


class _ExaspimPlatform(_PlatformModel):
    """Model exaSPIM."""

    name: Literal["ExaSPIM platform"] = "ExaSPIM platform"
    abbreviation: Literal["exaSPIM"] = "exaSPIM"


class _FipPlatform(_PlatformModel):
    """Model FIP."""

    name: Literal["Frame-projected independent-fiber photometry platform"] = (
        "Frame-projected independent-fiber photometry platform"
    )
    abbreviation: Literal["FIP"] = "FIP"


class _HcrPlatform(_PlatformModel):
    """Model HCR."""

    name: Literal["Hybridization chain reaction platform"] = "Hybridization chain reaction platform"
    abbreviation: Literal["HCR"] = "HCR"


class _HsfpPlatform(_PlatformModel):
    """Model HSFP."""

    name: Literal["Hyperspectral fiber photometry platform"] = (
        "Hyperspectral fiber photometry platform"
    )
    abbreviation: Literal["HSFP"] = "HSFP"


class _IsiPlatform(_PlatformModel):
    """Model ISI."""

    name: Literal["Intrinsic signal imaging platform"] = "Intrinsic signal imaging platform"
    abbreviation: Literal["ISI"] = "ISI"


class _MerfishPlatform(_PlatformModel):
    """Model MERFISH."""

    name: Literal["MERFISH platform"] = "MERFISH platform"
    abbreviation: Literal["MERFISH"] = "MERFISH"


class _MriPlatform(_PlatformModel):
    """Model MRI."""

    name: Literal["Magnetic resonance imaging platform"] = "Magnetic resonance imaging platform"
    abbreviation: Literal["MRI"] = "MRI"


class _MesospimPlatform(_PlatformModel):
    """Model mesoSPIM."""

    name: Literal["MesoSPIM platform"] = "MesoSPIM platform"
    abbreviation: Literal["mesoSPIM"] = "mesoSPIM"


class _Motor_ObservatoryPlatform(_PlatformModel):
    """Model motor-observatory."""

    name: Literal["Motor observatory platform"] = "Motor observatory platform"
    abbreviation: Literal["motor-observatory"] = "motor-observatory"


class _Multiplane_OphysPlatform(_PlatformModel):
    """Model multiplane-ophys."""

    name: Literal["Multiplane optical physiology platform"] = (
        "Multiplane optical physiology platform"
    )
    abbreviation: Literal["multiplane-ophys"] = "multiplane-ophys"


class _Slap2Platform(_PlatformModel):
    """Model SLAP2."""

    name: Literal["SLAP2 platform"] = "SLAP2 platform"
    abbreviation: Literal["SLAP2"] = "SLAP2"


class _Single_Plane_OphysPlatform(_PlatformModel):
    """Model single-plane-ophys."""

    name: Literal["Single-plane optical physiology platform"] = (
        "Single-plane optical physiology platform"
    )
    abbreviation: Literal["single-plane-ophys"] = "single-plane-ophys"


class _SmartspimPlatform(_PlatformModel):
    """Model SmartSPIM."""

    name: Literal["SmartSPIM platform"] = "SmartSPIM platform"
    abbreviation: Literal["SmartSPIM"] = "SmartSPIM"


class Platform:
    """Platforms."""

    BEHAVIOR = _BehaviorPlatform()
    CONFOCAL = _ConfocalPlatform()
    ECEPHYS = _EcephysPlatform()
    EXASPIM = _ExaspimPlatform()
    FIP = _FipPlatform()
    HCR = _HcrPlatform()
    HSFP = _HsfpPlatform()
    ISI = _IsiPlatform()
    MERFISH = _MerfishPlatform()
    MRI = _MriPlatform()
    MESOSPIM = _MesospimPlatform()
    MOTOR_OBSERVATORY = _Motor_ObservatoryPlatform()
    MULTIPLANE_OPHYS = _Multiplane_OphysPlatform()
    SLAP2 = _Slap2Platform()
    SINGLE_PLANE_OPHYS = _Single_Plane_OphysPlatform()
    SMARTSPIM = _SmartspimPlatform()

    ALL = tuple(_PlatformModel.__subclasses__())

    ONE_OF = Annotated[
        Union[tuple(_PlatformModel.__subclasses__())],
        Field(discriminator="name"),
    ]

    abbreviation_map = {m().abbreviation: m() for m in ALL}

    @classmethod
    def from_abbreviation(cls, abbreviation: str) -> Optional[_PlatformModel]:
        """
        Get platform from abbreviation.

        Parameters
        ----------
        abbreviation : str

        Returns
        -------
        Optional[_PlatformModel]
          The platform, or None if the abbreviation isn't found.
        """
        return cls.abbreviation_map.get(abbreviation, None)
