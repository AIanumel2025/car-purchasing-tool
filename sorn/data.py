from decimal import Decimal

# SORN (Statutory Off Road Notification)

make_a_sorn = "https://www.gov.uk/make-a-sorn"
sorn_overview = "https://www.gov.uk/sorn-statutory-off-road-notification"
tax_refund = "https://www.gov.uk/vehicle-tax-refund"
sorn_myths = "https://www.gov.uk/government/news/dvla-busts-9-myths-around-sorn-statutory-off-road-notification"

sorn_fee = {
    "value": Decimal("0"), # making a SORN is free
    "source": make_a_sorn,
    }

no_tax_no_sorn_fine = {
    "value": Decimal("80"), # automatic fine if the car is neither taxed nor SORN
    "source": sorn_overview,
    }

using_sorn_car_fine = {
    "value": Decimal("2500"), # the most a court can fine you for using a SORN car on the road
    "source": sorn_overview,
    }

rules = [
    {"text": "Make a SORN when you keep a car off public roads (for example in a garage or on a private drive) and want to stop taxing and insuring it.",
     "source": sorn_overview},
    {"text": "Making a SORN is free and you do not need to renew it. It lasts until you tax, sell or scrap the car.",
     "source": make_a_sorn},
    {"text": "DVLA refunds any full calendar months of vehicle tax left when you make a SORN.",
     "source": tax_refund},
    {"text": "A SORN car can only be driven on a public road to or from a pre-booked MOT or other test appointment.",
     "source": sorn_overview},
    {"text": "Using a SORN car on the road for anything else can lead to a court fine of up to £2,500.",
     "source": sorn_overview},
    {"text": "If a car is neither taxed nor SORN you are fined £80 automatically.",
     "source": sorn_overview},
    {"text": "Buying a car that is on SORN: the SORN does not pass to you. Tax it before you drive it, or make a new SORN if it will stay off the road.",
     "source": make_a_sorn},
    {"text": "You can stop insurance while the car is on SORN, but keep fire and theft cover if you want the car protected.",
     "source": sorn_myths},
    ]
