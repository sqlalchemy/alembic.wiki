from __future__ import with_statement
from alembic import context
from sqlalchemy import engine_from_config
from pyramid.paster import get_appsettings, setup_logging
from pyramid.config import Configurator

from vms.sqla_base import DBSession, Base, table_args

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

setup_logging(config.config_file_name)

engine = engine_from_config(config.get_section('app:main'), 'sqlalchemy.')
DBSession.configure(bind=engine)

target_metadata = Base.metadata


def include_symbol(tablename, schema):
    return schema == table_args['schema']


def run_migrations_offline():
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """

    context.configure(url=engine.url,
                      include_schemas=True,
                      include_symbol=include_symbol,
                      target_metadata=target_metadata,
                      version_table_schema='public')

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """

    connection = engine.connect()
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        version_table_schema='public'
    )

    settings = get_appsettings(config.config_file_name)
    pyramid_config = Configurator(settings=settings)
    pyramid_config.include('pyramid_foundation_api_form')

    try:
        with context.begin_transaction():
            context.run_migrations()
    finally:
        connection.close()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
