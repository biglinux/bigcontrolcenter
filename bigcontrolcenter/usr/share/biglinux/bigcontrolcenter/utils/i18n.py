"""The gettext catalog of the control center, loaded once."""

import gettext

_ = gettext.translation(  # noqa: TID251 - the one place the catalog loads
    "bigcontrolcenter", localedir="/usr/share/locale", fallback=True
).gettext
