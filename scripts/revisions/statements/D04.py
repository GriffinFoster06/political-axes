"""Housing and land use."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from statement_kit import S, write, write_clarity  # noqa: E402

C, T = {}, {}

C["zoning_density"] = {
    "why": "Ambiguity pass: the question asked what cities should allow, but option 0 required cities (who decides?) and option 2 handed the decision to neighborhoods. The options are now all about what gets allowed. 'Apartment buildings' now has a size.",
    "stem": "What should be allowed in city and suburban neighborhoods now zoned only for single-family houses?",
    "scope": "Neighborhoods in cities and suburbs with high housing costs. Whether states should override local zoning is asked next.",
    "options": {
        "0": "Apartment buildings (5 or more homes) in most of these neighborhoods",
        "1": "Duplexes, triplexes and townhomes, but not apartment buildings of 5 or more homes",
        "2": "More homes only where the neighborhood itself agrees",
        "3": "Single-family houses only, as now",
    },
}
T["zoning_density"] = [
    S("Allow apartment buildings in most neighborhoods now zoned for single-family houses.",
      yes=["Ending single-family-only zoning in high-cost cities and suburbs", "Buildings of 5 or more homes on most residential streets"],
      no=["Keeping neighborhoods limited to single houses"]),
    S("Allow duplexes, triplexes and townhomes in single-family neighborhoods, but not apartment buildings.",
      yes=["Two- to four-unit homes and townhomes on single-family lots"],
      no=["Buildings of 5 or more homes in those neighborhoods", "Keeping single-family-only zoning"]),
    S("Allow more homes only where the neighborhood agrees.",
      yes=["Neighborhood votes or local boards deciding on new housing types"],
      no=["Allowing more homes over a neighborhood's objection"]),
    S("Keep single-family zoning.",
      yes=["Neighborhoods limited to one house per lot"],
      no=["Duplexes, townhomes or apartments in those neighborhoods"]),
]

T["zoning_state_override"] = [
    S("States should override local zoning whenever cities fall short of housing goals.",
      yes=["State laws forcing cities to allow more homes when they miss targets"],
      no=["Leaving zoning entirely to cities"]),
    S("States should override local zoning only near transit and job centers.",
      yes=["State-required apartments near train stations and job hubs"],
      no=["Statewide overrides everywhere", "No state role"]),
    S("Zoning should stay local.",
      yes=["Cities and towns setting their own zoning"],
      no=["State laws overriding local zoning"]),
]

T["housing_approval"] = [
    S("Housing that meets every rule should be approved automatically.",
      yes=["By-right approval with no hearings", "Ending lawsuits that delay rule-following projects"],
      no=["Public hearings for projects that already follow the rules"]),
    S("Approve rule-following housing after a short public comment period.",
      yes=["A brief comment period, then approval"],
      no=["Long hearings and lawsuits", "Approval with no public input"]),
    S("Neighbors should have a say through hearings and the right to sue.",
      yes=["Public hearings and lawsuits over new housing, even if it meets the rules"],
      no=["Automatic approval"]),
]

C["rent_control"] = {
    "why": "Ambiguity pass: the stem asked whether cities should be 'allowed' to cap rent, but the options were about the caps themselves, so 'No limits' also meant banning cities from deciding. Option 1 bundled an exemption for new buildings, and 'a few percent' had no size.",
    "stem": "What limit, if any, should there be on how much landlords can raise the rent each year?",
    "scope": "Limits for existing tenants in existing buildings. This is about the rule you want, not which level of government should set it.",
    "options": {
        "0": "A strict limit: no more than inflation",
        "1": "A moderate limit: inflation plus up to about 5 percentage points",
        "2": "Limits only temporarily, during declared emergencies",
    },
}
T["rent_control"] = [
    S("Rent increases for existing tenants should be capped at inflation.",
      yes=["Capping yearly rent increases for existing tenants at inflation"],
      no=["Caps above inflation", "No limits"]),
    S("Rent increases should be capped at inflation plus up to about 5 points.",
      yes=["Caps of about inflation plus a few points, up to about 5"],
      no=["Strict inflation-only caps", "No limits"]),
    S("Limit rent increases only temporarily, during declared emergencies.",
      yes=["Emergency caps after disasters"],
      no=["Permanent rent control"]),
    S("No limits on rent increases.",
      yes=["Letting landlords set rents freely"],
      no=["Any permanent or emergency rent cap"]),
]

T["eviction_cause"] = [
    S("Landlords should need a specific reason to evict or not renew any tenant.",
      yes=["Just-cause eviction rules for all tenants"],
      no=["Ending a lease just because its term is up"]),
    S("Landlords should need a reason only for tenants who've lived there a year or more.",
      yes=["Just-cause protection after a year"],
      no=["Protection from day one", "No protection at all"]),
    S("Landlords can end a lease when its term ends.",
      yes=["Non-renewal without giving a reason"],
      no=["Just-cause eviction laws"]),
]

T["rent_vouchers"] = [
    S("Every eligible low-income family should get federal rent help.",
      yes=["Funding vouchers for all eligible households, up from about 1 in 4"],
      no=["Keeping help limited by funding"]),
    S("Help more families with rent vouchers than today.",
      yes=["Expanding voucher funding"],
      no=["Covering every eligible family", "Cutting vouchers"]),
    S("Keep rent help at about today's level.",
      yes=["Today's voucher funding"],
      no=["Expanding or cutting it"]),
    S("Help fewer families with rent; rely more on the private market.",
      yes=["Cutting federal rental help"],
      no=["Expanding vouchers"]),
]

T["public_housing"] = [
    S("Government should build and own a large amount of housing for people of all incomes.",
      yes=["Large-scale public housing open to all incomes, like Vienna's"],
      no=["Leaving housing to private builders"]),
    S("Government should build and own housing for low-income people.",
      yes=["More public housing for low-income families"],
      no=["Public housing for all incomes", "Leaving it all to the market"]),
    S("Government should pay private builders through tax credits instead of owning housing.",
      yes=["Tax credits for private affordable housing"],
      no=["Government-owned housing"]),
    S("Leave housing to the market.",
      yes=["No government building or subsidizing of housing"],
      no=["Public housing", "Affordable-housing tax credits"]),
]

T["encampments"] = [
    S("Allow people to camp in public until there's enough shelter or housing.",
      yes=["Letting people stay on sidewalks and in parks when they have nowhere else"],
      no=["Clearing camps without a place to go", "Fines or jail for camping"]),
    S("Clear camps only after offering each person a shelter bed.",
      yes=["Clearing camps once a bed is offered"],
      no=["Clearing without an offer", "Letting camps stay when beds are available"]),
    S("Ban camping and clear camps, even without enough shelter beds.",
      yes=["Clearing camps whether or not shelter is available"],
      no=["Letting people camp on sidewalks or in parks"]),
    S("Ban camping, with fines or jail for people who don't move.",
      yes=["Fines or jail for refusing to leave a camp"],
      no=["Tolerating public camping"]),
]

T["housing_first"] = [
    S("House homeless people first, with no requirement to be sober or in treatment.",
      yes=["Giving housing without conditions on drug use or treatment"],
      no=["Requiring sobriety or treatment first"]),
    S("House people first, but require treatment to keep the housing.",
      yes=["Housing tied to staying in treatment"],
      no=["Housing with no conditions", "Requiring sobriety before housing"]),
    S("Treatment or sobriety should come first, before housing.",
      yes=["Making sobriety or treatment a condition for getting housing"],
      no=["Housing with no conditions"]),
]

T["involuntary_treatment"] = [
    S("Keep treatment voluntary except when someone is an immediate danger.",
      yes=["Today's immediate-danger standard"],
      no=["Committing people who can't meet basic needs"]),
    S("Also require treatment when people can't meet basic needs like food and shelter.",
      yes=["Widening involuntary treatment to people who can't care for themselves"],
      no=["Keeping the narrow danger standard", "Long required hospital stays"]),
    S("Make it much easier to require treatment, including longer hospital stays.",
      yes=["Broader involuntary commitment", "Longer required hospital stays"],
      no=["Today's narrow standard"]),
]

C["investor_homes"] = {
    "why": "Ambiguity pass: option 2 was a reason ('they add rental housing') rather than a policy.",
    "options": {
        "2": "Yes, with no special limits",
    },
}
T["investor_homes"] = [
    S("Ban large investment firms from buying single-family homes to rent out.",
      yes=["Barring firms with hundreds of homes from buying more"],
      no=["Letting large investors buy houses"]),
    S("Allow large investors to buy homes, but with limits or extra taxes.",
      yes=["Caps or extra taxes on large investors' home purchases"],
      no=["An outright ban", "No limits"]),
    S("Let large investment firms buy homes to rent, with no special limits.",
      yes=["No limits on investor purchases"],
      no=["Bans or extra taxes on investors"]),
]

T["short_term_rentals"] = [
    S("Ban short-term rentals like Airbnb in most neighborhoods.",
      yes=["Banning whole-home nightly rentals in residential areas"],
      no=["Allowing them with registration"]),
    S("Allow short-term rentals only in the owner's own home.",
      yes=["Renting your own home or a room in it", "Banning investor-owned nightly rentals"],
      no=["Allowing any whole home to be rented nightly"]),
    S("Allow short-term rentals with registration and taxes.",
      yes=["Registration and hotel-style taxes for short-term rentals"],
      no=["Banning short-term rentals", "No rules"]),
    S("No limits on short-term rentals.",
      yes=["Letting owners rent their homes by the night freely"],
      no=["Bans or registration rules"]),
]

C["mortgage_deduction"] = {
    "why": "Ambiguity pass: option 0 bundled what to do with the savings, and 'smaller mortgages' had no threshold. Overhaul: plainer wording; the meaning is unchanged.",
    "context": "Today the deduction covers interest on up to $750,000 of mortgage debt.",
    "options": {
        "0": "No; end it",
        "1": "Keep it, but only for mortgages smaller than today's $750,000 limit",
    },
    "scope": "Today this tax break mostly helps higher-income homeowners who list their deductions.",
}
T["mortgage_deduction"] = [
    S("End the mortgage interest deduction.",
      yes=["Repealing the mortgage interest deduction"],
      no=["Keeping the deduction in any form"]),
    S("Keep the mortgage interest deduction, but lower the $750,000 limit.",
      yes=["A mortgage limit below $750,000 for the deduction"],
      no=["Ending the deduction", "Keeping today's $750,000 limit"]),
    S("Keep the mortgage interest deduction as it is.",
      yes=["Today's deduction, on up to $750,000 of mortgage debt"],
      no=["Cutting or expanding the deduction"]),
    S("Expand the mortgage interest deduction to help more homeowners.",
      yes=["Letting homeowners who don't itemize claim the deduction", "A limit above $750,000"],
      no=["Limiting or repealing the deduction"]),
]

C["transit_vs_roads"] = {
    "why": "Didn't say what kinds of spending are in play. Ambiguity pass: 'much more' and 'somewhat more' had no size.",
    "scope": "Federal and state transportation spending. Transit means buses, subways, light rail and commuter trains; roads means highways, new lanes and bridges.",
    "definitions": [
        {
            "term": "much more to transit",
            "text": "Moving a quarter or more of today's road money to transit.",
        },
        {
            "term": "somewhat more to transit",
            "text": "Moving less than a quarter of today's road money to transit.",
        },
    ],
}
T["transit_vs_roads"] = [
    S("Shift much more transportation money to transit and away from new roads.",
      yes=["Large increases for buses, subways and trains", "Fewer new highways and lanes"],
      no=["Today's split"]),
    S("Shift somewhat more transportation money to transit.",
      yes=["Modest increases for buses and trains"],
      no=["Cutting highway building sharply", "More for roads"]),
    S("Keep about today's split between transit and roads.",
      yes=["Today's transportation budgets"],
      no=["Shifting money either way"]),
    S("Put more transportation money into roads and highways.",
      yes=["More highways, lanes and bridges", "Less for transit"],
      no=["Shifting money to transit"]),
]

T["parking_minimums"] = [
    S("Cities shouldn't require any parking for new homes; builders decide.",
      yes=["Ending parking minimums everywhere"], no=["Required parking spaces for new homes"]),
    S("No parking requirements within a half mile of frequent transit; keep them elsewhere.",
      yes=["Ending parking minimums near train stations and frequent bus lines"], no=["Ending parking minimums everywhere", "Keeping parking minimums near transit"]),
    S("Cities should keep requiring parking spaces for new homes everywhere.",
      yes=["Parking minimums for all new homes and apartments"], no=["Ending parking minimums, even near transit"]),
]

T["transit_apartments"] = [
    S("Allow apartment buildings of up to 5 stories on every street within a half mile of a train station.",
      yes=["5-story apartments on house-only streets near stations"], no=["Keeping house-only zoning near stations"]),
    S("Allow 5-story apartments near train stations only along main streets.",
      yes=["Apartments on main streets near stations"], no=["Apartments on side streets of houses", "Keeping today's rules everywhere"]),
    S("Keep each city's current height and zoning rules near train stations.",
      yes=["Local height and zoning limits near stations"], no=["Allowing 5-story apartments where houses-only rules apply now"]),
]

T["housing_permit_deadline"] = [
    S("Cities should decide housing permits within 60 days, or the permit is approved automatically.",
      yes=["A 60-day deadline", "Automatic approval when cities miss it"], no=["Open-ended permit reviews"]),
    S("Cities should decide housing permits within 60 days, but without automatic approval.",
      yes=["A 60-day deadline"], no=["Automatic approval", "No deadline"]),
    S("No fixed deadline for cities to decide on housing permits.",
      yes=["Letting cities take as long as they need"], no=["A permit deadline"]),
]

T["infill_review"] = [
    S("Exempt all housing in built-up neighborhoods from environmental reviews that can be used to delay it in court.",
      yes=["Ending these reviews and lawsuits for housing in built-up areas"], no=["Full environmental review for that housing"]),
    S("Exempt only projects of 20 homes or fewer, or homes for low-income families.",
      yes=["Exemptions for small projects and low-income housing"], no=["Exempting larger market-rate projects", "No exemptions"]),
    S("Keep the full environmental review for all housing.",
      yes=["Environmental studies and lawsuits for every housing project"], no=["Exemptions for housing"]),
]

if __name__ == "__main__":
    write("D04", T)
    write_clarity("D04", C)
