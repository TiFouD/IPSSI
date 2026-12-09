from datetime import date
from typing import Optional

from sqlalchemy import (
    Date,
    ForeignKey,
    Index,
    Integer,
    PrimaryKeyConstraint,
    String,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Enterprise(Base):
    __tablename__ = "enterprise"

    EnterpriseNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    Status: Mapped[Optional[str]] = mapped_column(String(10))
    JuridicalSituation: Mapped[Optional[int]] = mapped_column(Integer)
    TypeOfEnterprise: Mapped[Optional[int]] = mapped_column(Integer)
    JuridicalForm: Mapped[Optional[int]] = mapped_column(Integer)
    JuridicalFormCAC: Mapped[Optional[int]] = mapped_column(Integer)
    StartDate: Mapped[Optional[date]] = mapped_column(Date)

    establishments: Mapped[list["Establishment"]] = relationship(
        back_populates="enterprise", cascade="all, delete-orphan"
    )
    branches: Mapped[list["Branch"]] = relationship(
        back_populates="enterprise", cascade="all, delete-orphan"
    )


class Establishment(Base):
    __tablename__ = "establishment"

    EstablishmentNumber: Mapped[str] = mapped_column(String(20), primary_key=True)
    StartDate: Mapped[Optional[date]] = mapped_column(Date)
    EnterpriseNumber: Mapped[str] = mapped_column(
        String(20),
        ForeignKey("enterprise.EnterpriseNumber", name="fk_establishment_enterprise"),
        nullable=False,
    )

    enterprise: Mapped["Enterprise"] = relationship(back_populates="establishments")


class Branch(Base):
    __tablename__ = "branch"

    Id: Mapped[str] = mapped_column(String(30), primary_key=True)
    StartDate: Mapped[Optional[date]] = mapped_column(Date)
    EnterpriseNumber: Mapped[str] = mapped_column(
        String(20),
        ForeignKey("enterprise.EnterpriseNumber", name="fk_branch_enterprise"),
        nullable=False,
    )

    enterprise: Mapped["Enterprise"] = relationship(back_populates="branches")


class Code(Base):
    __tablename__ = "code"

    Category: Mapped[str] = mapped_column(String(50), primary_key=True)
    Code: Mapped[str] = mapped_column(String(20), primary_key=True)
    Language: Mapped[str] = mapped_column(String(10), primary_key=True)
    Description: Mapped[Optional[str]] = mapped_column(String(255))


class Activity(Base):
    __tablename__ = "activity"
    __table_args__ = (
        PrimaryKeyConstraint(
            "EntityNumber", "ActivityGroup", "NaceVersion", "NaceCode", "Classification"
        ),
        Index("idx_activity_entity", "EntityNumber"),
    )

    EntityNumber: Mapped[str] = mapped_column(String(20), nullable=False)
    ActivityGroup: Mapped[Optional[str]] = mapped_column(String(20))
    NaceVersion: Mapped[Optional[int]] = mapped_column(Integer)
    NaceCode: Mapped[Optional[str]] = mapped_column(String(20))
    Classification: Mapped[Optional[str]] = mapped_column(String(20))


class Address(Base):
    __tablename__ = "address"
    __table_args__ = (
        PrimaryKeyConstraint("EntityNumber", "TypeOfAddress"),
        Index("idx_address_entity", "EntityNumber"),
    )

    EntityNumber: Mapped[str] = mapped_column(String(20), nullable=False)
    TypeOfAddress: Mapped[Optional[str]] = mapped_column(String(20))
    CountryNL: Mapped[Optional[str]] = mapped_column(String(100))
    CountryFR: Mapped[Optional[str]] = mapped_column(String(100))
    Zipcode: Mapped[Optional[str]] = mapped_column(String(20))
    MunicipalityNL: Mapped[Optional[str]] = mapped_column(String(100))
    MunicipalityFR: Mapped[Optional[str]] = mapped_column(String(100))
    StreetNL: Mapped[Optional[str]] = mapped_column(String(150))
    StreetFR: Mapped[Optional[str]] = mapped_column(String(150))
    HouseNumber: Mapped[Optional[str]] = mapped_column(String(20))
    Box: Mapped[Optional[str]] = mapped_column(String(20))
    DateStrikingOff: Mapped[Optional[date]] = mapped_column(Date)


class Contact(Base):
    __tablename__ = "contact"
    __table_args__ = (
        PrimaryKeyConstraint("EntityNumber", "EntityContact", "ContactType", "Value"),
        Index("idx_contact_entity", "EntityNumber"),
    )

    EntityNumber: Mapped[str] = mapped_column(String(20), nullable=False)
    EntityContact: Mapped[Optional[str]] = mapped_column(String(20))
    ContactType: Mapped[Optional[str]] = mapped_column(String(20))
    Value: Mapped[Optional[str]] = mapped_column(String(255))


class Denomination(Base):
    __tablename__ = "denomination"
    __table_args__ = (
        PrimaryKeyConstraint(
            "EntityNumber", "Language", "TypeOfDenomination", "Denomination"
        ),
        Index("idx_denomination_entity", "EntityNumber"),
    )

    EntityNumber: Mapped[str] = mapped_column(String(20), nullable=False)
    Language: Mapped[Optional[str]] = mapped_column(String(10))
    TypeOfDenomination: Mapped[Optional[str]] = mapped_column(String(20))
    Denomination: Mapped[Optional[str]] = mapped_column(String(255))
