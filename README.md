# django-cms-plugin-tester
A dummy djangocms project to be included as a submodule in your own djangocms plugin repository, for easy testing.

It supports django 4.2+ and django-cms 3.11+ (with djangocms-versioning and djangocms-admin-style, if installed).

Extend `test_app.settings` in the settings of your plugin (eg. `from test_app.settings import *` then
`INSTALLED_APPS += ["my_plugin"]`), put the directory of this repository in `sys.path`, then run the usual
`migrate`, `createsuperuser` and `runserver` commands of `manage.py`.

By default, data is stored in a temporary sqlite file (`django_cms_plugin_tester.sqlite3` in the temporary directory
of the system), whose path can be changed with the `DJANGO_TEST_DB_PATH` environment variable.
