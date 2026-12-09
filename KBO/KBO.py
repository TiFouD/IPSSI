from db import engine
from db import SessionLocal
from sqlalchemy import select, func, exists
from sqlalchemy.orm import Session
from models import *

# 1
def get_enterprises_bruxelles():
    with SessionLocal() as session:
        request = (
            select(Enterprise.EnterpriseNumber, Denomination.Denomination)
            .join(Address, Enterprise.EnterpriseNumber == Address.EntityNumber)
            .join(Denomination, Enterprise.EnterpriseNumber == Denomination.EntityNumber)
            .where(
                Address.TypeOfAddress == "REGO",
                Address.MunicipalityFR == "Bruxelles",
                Denomination.Language == "2",
                Denomination.TypeOfDenomination == "001",
            )
            .distinct()
        )
        result = session.execute(request).all()
        return result

# 2
def get_old_active_enterprises_without_phone():
    cutoff_date = date(1926, 12, 9)
    has_phone = exists().where(
        Contact.EntityNumber == Enterprise.EnterpriseNumber,
        Contact.ContactType == "TEL",
    )
    with SessionLocal() as session:
        request = select(Enterprise.EnterpriseNumber, Enterprise.StartDate).where(
            Enterprise.Status == "AC",
            Enterprise.StartDate.is_not(None),
            Enterprise.StartDate < cutoff_date,
            ~has_phone,
        )
        result = session.execute(request).all()
        return result

# 3
def get_top_enterprises_by_establishments():
    nb_establishments = func.count(Establishment.EstablishmentNumber).label(
        "nb_establishments"
    )
    with SessionLocal() as session:
        request = (
            select(Enterprise.EnterpriseNumber, nb_establishments)
            .join(
                Establishment,
                Enterprise.EnterpriseNumber == Establishment.EnterpriseNumber,
            )
            .group_by(Enterprise.EnterpriseNumber)
            .order_by(nb_establishments.desc())
            .limit(10)
        )
        result = session.execute(request).all()
        return result

# 4
def get_active_enterprises_by_juridical_form():
    nb_enterprises = func.count(Enterprise.EnterpriseNumber).label("nb_enterprises")
    with SessionLocal() as session:
        request = (
            select(Code.Description, nb_enterprises)
            .join(Code, Enterprise.JuridicalForm == Code.Code)
            .where(
                Enterprise.Status == "AC",
                Code.Category == "JuridicalForm",
                Code.Language == "FR",
            )
            .group_by(Code.Code, Code.Description)
            .order_by(nb_enterprises.desc())
        )
        result = session.execute(request).all()
        return result

# 5
def get_nace_code_restauration():
    with SessionLocal() as session:
        request = select(Code.Code, Code.Description).where(
            Code.Description.like("%Restauration à service complet%")
        )
        result = session.execute(request).all()
        print(result)
        return result

def get_enterprises_restauration_service_complet():
    with SessionLocal() as session:
        code_subquery = select(Code.Code).where(
            Code.Description.like("%Restauration à service complet%")
        )
        request = (
            select(Enterprise.EnterpriseNumber, Activity.NaceCode)
            .join(Activity, Enterprise.EnterpriseNumber == Activity.EntityNumber)
            .where(
                Activity.Classification == "MAIN",
                Activity.NaceVersion == 2025,
                Activity.NaceCode.in_(code_subquery),
            )
            .distinct()
        )
        result = session.execute(request).all()
        return result

print(get_nace_code_restauration())
print(get_enterprises_restauration_service_complet())