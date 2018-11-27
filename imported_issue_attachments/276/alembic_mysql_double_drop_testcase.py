#!/usr/bin/env python

import pprint

from alembic.migration import MigrationContext
from alembic.autogenerate import compare_metadata
from sqlalchemy import *


engine = create_engine('mysql://root@localhost/test')
conn = engine.connect()

# Delete old table, if it exists
meta = MetaData(conn)
if 'unq_idx' in meta.tables:
    meta.tables['unq_idx'].drop()


# Create reference table
meta = MetaData()
Table('unq_idx', meta,
      Column('id', Integer, primary_key=True),
      Column('s', String(20)),
      Column('r', String(20)),
# Either a Unique Constraint or a Unique Index will trigger the duplicate
# remove
#      UniqueConstraint('s', name='test_uc_1'),
      Index('test_ui_1', 'r', unique=True),
      mysql_engine='InnoDB'
      )
meta.create_all(conn)


# Define model table
model = MetaData()
Table('unq_idx', model,
      Column('id', Integer, primary_key=True),
      Column('s', String(20)),
      Column('r', String(20)),
      mysql_engine='InnoDB'
      )

# Use alembic to generate differences
context = MigrationContext.configure(conn)
diff = compare_metadata(context, model)
# Should only see one remove
pprint.pprint(diff)
