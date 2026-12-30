"""Constants for the Parcel Aggregator integration."""

from enum import StrEnum

from homeassistant.const import Platform

DOMAIN = "parcel_aggregator"

PLATFORMS = [Platform.CALENDAR, Platform.SENSOR]


class ParcelStatus(StrEnum):
    """Carrier-agnostic parcel status.

    Mirrors the enum the per-carrier integrations (DHL, DPD, PostNL)
    publish on the ``status`` field of each normalised parcel. Kept in
    sync with those repositories so cross-carrier automations can target
    ``status: out_for_delivery`` regardless of which integration fired
    the event.
    """

    REGISTERED = "registered"
    IN_TRANSIT = "in_transit"
    OUT_FOR_DELIVERY = "out_for_delivery"
    AT_PICKUP_POINT = "at_pickup_point"
    DELIVERED = "delivered"
    RETURNING = "returning"
    PROBLEM = "problem"
    UNKNOWN = "unknown"


# Integration domains the aggregator knows how to read entities from.
# Maps the HA integration domain → human-friendly carrier label used in attributes.
KNOWN_CARRIERS: dict[str, str] = {
    "acs_courier": "ACS Courier",
    "airmee": "Airmee",
    "amazon_orders": "Amazon",
    "ampere": "Ampère",
    "an_post": "An Post",
    "apple_express": "Apple Express",
    "aramex": "Aramex",
    "asendia": "Asendia",
    "better_trucks": "Better Trucks",
    "boxnow": "BoxNow",
    "bpost": "bpost",
    "budbee": "Budbee",
    "burd": "Burd",
    "cainiao": "Cainiao",
    "canada_post": "Canada Post",
    "canpar": "Canpar",
    "cargus": "Cargus",
    "cdl_last_mile": "CDL Last Mile Solutions",
    "ceska_posta": "Ceska Posta",
    "colis_prive": "Colis Privé",
    "colisweb": "Colisweb",
    "correos": "Correos",
    "ctt": "CTT",
    "danske_fragtmaend": "Danske Fragtmænd",
    "dao": "DAO",
    "delhivery": "Delhivery",
    "dhl": "DHL (DE)",
    "dhl_nl": "DHL",
    "dpd": "DPD",
    "dragonfly": "Dragonfly",
    "dynalogic": "Dynalogic",
    "early_bird": "Early Bird",
    "econt": "Econt",
    "ecoscooting": "Ecoscooting",
    "elta_courier": "ELTA Courier",
    "emile": "eMile",
    "equick": "Equick",
    "evri": "Evri",
    "express_one": "Express One",
    "fan_courier": "FAN Courier",
    "fedex": "FedEx",
    "fourpx": "4PX",
    "geniki_taxydromiki": "Geniki Taxydromiki",
    "gls": "GLS",
    "gobolt": "GoBolt",
    "gofo": "GOFO Express",
    "helthjem": "Helthjem",
    "hermes": "Hermes",
    "hrvatska_posta": "Hrvatska pošta",
    "ics_courier": "ICS Courier",
    "inpost": "InPost",
    "instabox": "Instabox",
    "laposte": "La Poste",
    "magyar_posta": "Magyar Posta",
    "matkahuolto": "Matkahuolto",
    "meest": "Meest",
    "mondial_relay": "Mondial Relay",
    "nacex": "NACEX",
    "nationex": "Nationex",
    "nova_post": "Nova Post",
    "nz_post": "NZ Post",
    "oesterreichische_post": "Österreichische Post",
    "omniva": "Omniva",
    "ontrac": "OnTrac",
    "orlen_paczka": "ORLEN Paczka",
    "overseas_express": "Overseas Express",
    "paack": "Paack",
    "speedx": "SpeedX",
    "packeta": "Packeta",
    "pdn_express": "PDN Express",
    "planzer": "Planzer",
    "poczta_polska": "Poczta Polska",
    "posta_slovenije": "Pošta Slovenije",
    "posta_srbije": "Pošta Srbije",
    "poste_italiane": "Poste Italiane",
    "posten_bring": "Posten Bring",
    "posti": "Posti",
    "postnl": "PostNL",
    "postnord": "PostNord",
    "ppl_cz": "PPL CZ",
    "purolator": "Purolator",
    "quickpac": "Quickpac",
    "sameday": "Sameday",
    "seur": "SEUR",
    "shop_app": "Shop",
    "shopee_xpress": "Shopee Xpress",
    "slovak_parcel_service": "Slovak Parcel Service",
    "slovenska_posta": "Slovenská Pošta",
    "spee_dee_delivery": "Spee-Dee Delivery",
    "straightship": "Straightship",
    "sunyou": "SunYou",
    "swiss_post": "Swiss Post",
    "tipsa": "TIPSA",
    "trunkrs": "Trunkrs",
    "ukrposhta": "Ukrposhta",
    "uniuni": "UniUni",
    "ups": "UPS",
    "usps": "USPS",
    "vinted_go": "Vinted Go",
    "xlcourier": "XLCourier",
    "yanwen": "Yanwen",
    "yunexpress": "YunExpress",
}

# Per-carrier event-name prefix on the HA event bus. Carriers that have
# adopted the canonical event contract publish ``<prefix>_parcel_registered``
# and ``<prefix>_parcel_status_changed``. The aggregator subscribes to all
# of these and re-emits them under its own DOMAIN prefix, so users can
# write one carrier-agnostic automation.
#
# Carriers without an entry here are silently skipped — the state-attribute
# pass-through still works regardless. Add the carrier's domain once it
# ships the event contract.
CARRIER_EVENT_PREFIXES: dict[str, str] = {
    "acs_courier": "acs_courier",
    "airmee": "airmee",
    "amazon_orders": "amazon_orders",
    "amazon_shipping": "amazon_shipping",
    "ampere": "ampere",
    "an_post": "an_post",
    "apple_express": "apple_express",
    "aramex": "aramex",
    "asendia": "asendia",
    "better_trucks": "better_trucks",
    "boxnow": "boxnow",
    "bpost": "bpost",
    "budbee": "budbee",
    "burd": "burd",
    "cainiao": "cainiao",
    "canada_post": "canada_post",
    "canpar": "canpar",
    "cargus": "cargus",
    "cdl_last_mile": "cdl_last_mile",
    "ceska_posta": "ceska_posta",
    "colis_prive": "colis_prive",
    "colisweb": "colisweb",
    "correos": "correos",
    "ctt": "ctt",
    "danske_fragtmaend": "danske_fragtmaend",
    "dao": "dao",
    "delhivery": "delhivery",
    "dhl": "dhl",
    "dhl_nl": "dhl_nl",
    "dpd": "dpd",
    "dragonfly": "dragonfly",
    "dynalogic": "dynalogic",
    "early_bird": "early_bird",
    "econt": "econt",
    "ecoscooting": "ecoscooting",
    "elta_courier": "elta_courier",
    "emile": "emile",
    "equick": "equick",
    "evri": "evri",
    "express_one": "express_one",
    "fan_courier": "fan_courier",
    "fedex": "fedex",
    "fourpx": "fourpx",
    "geniki_taxydromiki": "geniki_taxydromiki",
    "gls": "gls",
    "gobolt": "gobolt",
    "gofo": "gofo",
    "helthjem": "helthjem",
    "hermes": "hermes",
    "hrvatska_posta": "hrvatska_posta",
    "ics_courier": "ics_courier",
    "inpost": "inpost",
    "instabox": "instabox",
    "laposte": "laposte",
    "magyar_posta": "magyar_posta",
    "matkahuolto": "matkahuolto",
    "meest": "meest",
    "mondial_relay": "mondial_relay",
    "nacex": "nacex",
    "nationex": "nationex",
    "nova_post": "nova_post",
    "nz_post": "nz_post",
    "oesterreichische_post": "oesterreichische_post",
    "omniva": "omniva",
    "ontrac": "ontrac",
    "orlen_paczka": "orlen_paczka",
    "overseas_express": "overseas_express",
    "paack": "paack",
    "speedx": "speedx",
    "packeta": "packeta",
    "pdn_express": "pdn_express",
    "planzer": "planzer",
    "poczta_polska": "poczta_polska",
    "posta_slovenije": "posta_slovenije",
    "posta_srbije": "posta_srbije",
    "poste_italiane": "poste_italiane",
    "posten_bring": "posten_bring",
    "posti": "posti",
    "postnl": "postnl",
    "postnord": "postnord",
    "ppl_cz": "ppl_cz",
    "purolator": "purolator",
    "quickpac": "quickpac",
    "sameday": "sameday",
    "seur": "seur",
    "shopee_xpress": "shopee_xpress",
    "slovak_parcel_service": "slovak_parcel_service",
    "slovenska_posta": "slovenska_posta",
    "spee_dee_delivery": "spee_dee_delivery",
    "straightship": "straightship",
    "sunyou": "sunyou",
    "swiss_post": "swiss_post",
    "tipsa": "tipsa",
    "trunkrs": "trunkrs",
    "ukrposhta": "ukrposhta",
    "uniuni": "uniuni",
    "ups": "ups",
    "usps": "usps",
    "vinted_go": "vinted_go",
    "xlcourier": "xlcourier",
    "yanwen": "yanwen",
    "yunexpress": "yunexpress",
}

EVENT_PARCEL_REGISTERED = f"{DOMAIN}_parcel_registered"
EVENT_PARCEL_STATUS_CHANGED = f"{DOMAIN}_parcel_status_changed"
EVENT_PARCEL_DELIVERED = f"{DOMAIN}_parcel_delivered"
EVENT_PARCEL_DELIVERY_TIME_CHANGED = f"{DOMAIN}_parcel_delivery_time_changed"
EVENT_OUTGOING_PARCEL_STATUS_CHANGED = f"{DOMAIN}_outgoing_parcel_status_changed"
EVENT_OUTGOING_PARCEL_DELIVERED = f"{DOMAIN}_outgoing_parcel_delivered"

# Shops list what was ordered, not where it is; when a carrier integration
# reports the same parcel, its record is richer, so shop sources are read last
# and lose the dedupe.
SHOP_DOMAINS: frozenset[str] = frozenset({"amazon_orders", "shop_app"})

# Source sensor unique_id suffix → aggregation bucket name.
#
# NB: ``_outgoing_delivered_parcels`` also ends with ``_delivered_parcels``,
# so matching MUST prefer the longest suffix (see ``_discover``) or delivered
# outgoing parcels would be mis-bucketed as incoming delivered.
SOURCE_SUFFIXES: dict[str, str] = {
    "_incoming_parcels": "incoming",
    "_en_route_to_pickup_point": "en_route_to_pickup_point",
    "_awaiting_pickup": "awaiting_pickup",
    "_outgoing_parcels": "outgoing",
    "_delivered_parcels": "delivered",
    "_outgoing_delivered_parcels": "outgoing_delivered",
}

# Attribute key on each source sensor that holds the parcel list.
# Every carrier-side sensor exposes `parcels` after the normalisation
# wave (DHL 2.0.0, DPD 2.0.0, PostNL 4.0.0); the old "shipments" key for
# outgoing is gone from all three.
ATTR_KEY_BY_BUCKET: dict[str, str] = {
    "incoming": "parcels",
    "en_route_to_pickup_point": "parcels",
    "awaiting_pickup": "parcels",
    "outgoing": "parcels",
    "delivered": "parcels",
    "outgoing_delivered": "parcels",
}
