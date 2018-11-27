#!/usr/bin/env python

from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from sqlalchemy import *


engine = create_engine('mysql://root@localhost/test')
opts = {
    'as_sql': True,
}
context = MigrationContext.configure(engine, opts=opts)

metadata = MetaData()
print compare_metadata(context, metadata)
