#!/usr/bin/env python

from alembic.migration import MigrationContext
from alembic.autogenerate import compare_metadata
from sqlalchemy import *


model = MetaData()
Table('unq_idx', model,
      Column('id', Integer, primary_key=True),
      Column('x', String(20)),
      Index('x', 'x', unique=True)
      )

engine = create_engine('mysql://root@localhost/test')
conn = engine.connect()

model.create_all(conn)

context = MigrationContext.configure(conn)
diff = compare_metadata(context, model)
print diff
