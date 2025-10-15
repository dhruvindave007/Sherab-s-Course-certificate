import datetime
import json

class EdxJSONEncoder(json.JSONEncoder):
    """Simplified replacement for Open edX's EdxJSONEncoder."""

    def default(self, o):
        if isinstance(o, datetime.datetime):
            return o.isoformat()
        return super().default(o)
