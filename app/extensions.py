"""Flask extension singletons.

Instantiated here (without an app) and bound in the application factory so
that the extensions can be imported anywhere without circular imports.
"""

from __future__ import annotations

from flask_compress import Compress
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect

db = SQLAlchemy()
csrf = CSRFProtect()
compress = Compress()
limiter = Limiter(key_func=get_remote_address)
