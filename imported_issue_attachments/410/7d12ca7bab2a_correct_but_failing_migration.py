"""Correct but failing migration

Revision ID: 7d12ca7bab2a
Revises: 616fc97dbc25
Create Date: 2017-02-15 13:09:30.380874

"""
import sqlalchemy as sa
from sqlalchemy.ext.declarative import declarative_base


# revision identifiers, used by Alembic.
revision = '7d12ca7bab2a'
down_revision = '616fc97dbc25'
branch_labels = None
depends_on = None


Base = declarative_base()


class Bar(Base):
    __tablename__ = 'bar'
    id = sa.Column(sa.Integer, primary_key=True)


def upgrade():
    Bar(id=1)


def downgrade():
    pass
