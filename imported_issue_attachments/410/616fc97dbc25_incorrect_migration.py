"""Incorrect migration

Revision ID: 616fc97dbc25
Revises:
Create Date: 2017-02-15 11:58:46.963896

"""
import sqlalchemy as sa
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

# revision identifiers, used by Alembic.
revision = '616fc97dbc25'
down_revision = None
branch_labels = None
depends_on = None


Base = declarative_base()


class Foo(Base):
    __tablename__ = 'foo'
    id = sa.Column(sa.Integer, primary_key=True)
    foo = relationship('NotExisting')


def upgrade():
    pass


def downgrade():
    pass
