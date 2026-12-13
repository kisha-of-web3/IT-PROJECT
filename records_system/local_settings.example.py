# Copy this file, name the copy local_settings.py, and fill in the values.
# local_settings.py is NOT uploaded to GitHub, so your secrets stay on your computer.

SECRET_KEY = "replace-with-a-long-random-string"

DB_PASSWORD = "replace-with-your-mysql-password"  # password of the MySQL user "dept_user"


# ---- Only on the live server: uncomment and fill in ----
# DEBUG = False
# ALLOWED_HOSTS = ["yourusername.pythonanywhere.com"]
# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.mysql",
#         "NAME": "yourusername$department_records",
#         "USER": "yourusername",
#         "PASSWORD": DB_PASSWORD,
#         "HOST": "yourusername.mysql.pythonanywhere-services.com",
#         "OPTIONS": {"charset": "utf8mb4"},
#     }
# }
