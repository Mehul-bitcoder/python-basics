# import arrow

# brewing_now = arrow.utcnow()
# brewing_now.to("Europe/Rome")

from collections import namedtuple

chaiProfile = namedtuple("chaiProfile", ["aroma", "taste", "thickness"])

print(f"chai profile", chaiProfile)
