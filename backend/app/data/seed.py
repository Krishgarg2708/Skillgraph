from app.data.taxonomy import TAXONOMY
from app.data.roles import ROLES
from app.data.projects import PROJECT_TEMPLATES
from app.data.opportunities import OPPORTUNITIES

def seed_snapshot():
    return {"taxonomy": TAXONOMY, "roles": ROLES, "projects": PROJECT_TEMPLATES, "opportunities": OPPORTUNITIES}
