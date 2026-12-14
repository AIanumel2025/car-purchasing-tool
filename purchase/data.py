from decimal import Decimal

# Government fees when you buy a car

first_registration_fee = {
    "value": Decimal("55"), # paid once when a brand new car is first registered with DVLA
    "source": "https://www.gov.uk/vehicle-registration/new-registrations-fee",
    }

change_of_keeper_fee = {
    "value": Decimal("0"), # telling DVLA you are the new keeper is free
    "source": "https://www.gov.uk/vehicle-registration/new-and-used-vehicles",
    }

replacement_logbook_fee = {
    "value": Decimal("25"), # only if the seller has no V5C or new keeper slip to give you
    "source": "https://www.gov.uk/tax-vehicle-without-v11-reminder",
    }

vehicle_tax_does_not_transfer = "https://www.gov.uk/vehicle-tax"


# Who you buy from changes your rights, the VAT and the extra fees you pay

consumer_rights_act = "https://www.legislation.gov.uk/ukpga/2015/15/section/22"
consumer_contracts_regs = "https://www.legislation.gov.uk/uksi/2013/3134/regulation/29"
auction_rule = "https://www.legislation.gov.uk/ukpga/2015/15/section/2"
used_car_checks = "https://www.gov.uk/checks-when-buying-a-used-car"
vat_margin_scheme = "https://www.gov.uk/guidance/vat-margin-schemes-for-second-hand-cars-and-other-vehicles-notice-7181"
vat_rates = "https://www.gov.uk/guidance/rates-of-vat-on-different-goods-and-services"

seller_types = {
    "dealer": {
        "label": "Dealer (showroom)",
        "fees": ["admin_fee"],
        "can_sell_new": True,
        "notes": [
            {"text": "Price includes VAT. New cars carry 20% VAT, used cars are usually sold under the VAT margin scheme, so you do not pay VAT on top.",
             "source": vat_margin_scheme},
            {"text": "The car must be of satisfactory quality, fit for purpose and as described. You can reject a faulty car for a full refund within 30 days.",
             "source": consumer_rights_act},
            {"text": "After 30 days you can ask for a repair or replacement, then a price reduction if that fails.",
             "source": consumer_rights_act},
            ],
        },
    "online_dealer": {
        "label": "Online dealer (bought at a distance)",
        "fees": ["admin_fee", "delivery_fee"],
        "can_sell_new": True,
        "notes": [
            {"text": "Same rights as a showroom dealer (satisfactory quality, 30 day right to reject).",
             "source": consumer_rights_act},
            {"text": "Extra 14 day cancellation right, for any reason, starting the day after you receive the car.",
             "source": consumer_contracts_regs},
            {"text": "Price includes VAT, as for a showroom dealer.",
             "source": vat_margin_scheme},
            ],
        },
    "private": {
        "label": "Private seller",
        "fees": ["history_check"],
        "can_sell_new": False,
        "notes": [
            {"text": "No VAT is charged by a private seller.",
             "source": vat_rates},
            {"text": "'Buyer beware': the car only has to be as described and the seller must own it. There is no right to reject for faults.",
             "source": used_car_checks},
            {"text": "Check the V5C logbook, the MOT history and that the car is not stolen or on finance before you pay.",
             "source": used_car_checks},
            ],
        },
    "auction": {
        "label": "Auction",
        "fees": ["buyer_premium", "history_check"],
        "can_sell_new": False,
        "notes": [
            {"text": "A used car bought at an auction you can attend in person is not a consumer sale, so most Consumer Rights Act rights do not apply.",
             "source": auction_rule},
            {"text": "The auction house adds a buyer's premium (a percentage of the hammer price). Read the auction terms, 'sold as seen' limits your rights.",
             "source": auction_rule},
            ],
        },
    }
