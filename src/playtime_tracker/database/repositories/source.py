from sqlalchemy import select
from sqlalchemy.orm import Session

from playtime_tracker.models.source import Source
from playtime_tracker.database.models.source import SourceModel

class SourceRepository:

    def __init__(self, session: Session):
        self.session = session

    def create(self, source: Source) -> Source:
        db_source = SourceModel(
            code=source.code,
            name=source.name
        )

        self.session.add(db_source)
        self.session.flush()

        return self._to_domain(db_source)

    def get_by_code(self, code: str) -> Source | None:
        db_source = self.session.scalar(
            select(SourceModel).where(
                SourceModel.code == code
            )
        )

        if db_source is None:
            return None

        return self._to_domain(db_source)

    def get_by_id(self, id: int) -> Source | None:
        db_source = self.session.scalar(
            select(SourceModel).where(
                SourceModel.id == id
            )
        )

        if db_source is None:
            return None

        return self._to_domain(db_source)

    def get_or_create(self, source: Source) -> Source:
        existing_source = self.get_by_code(source.code)

        if existing_source is not None:
            return existing_source

        return self.create(source)

    def get_all(self) -> list[Source]:
        sources = self.session.scalars(select(SourceModel)).all()

        return [self._to_domain(i) for i in sources]

    def _to_domain(self, db_source: SourceModel) -> Source:
        return Source(
            id=db_source.id,
            code=db_source.code,
            name=db_source.name
        )

