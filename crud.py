from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

import models
import schemas


async def create_contact(db: AsyncSession, contact: schemas.ContactCreate):
    new_contact = models.Contact(
        name=contact.name,
        mobile_number=contact.mobile_number
    )
    db.add(new_contact)
    await db.commit()
    await db.refresh(new_contact)
    return new_contact


async def get_contacts(db: AsyncSession):
    result = await db.execute(select(models.Contact))
    return result.scalars().all()