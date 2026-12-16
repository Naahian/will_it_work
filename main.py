import check_steup
from parser import *


if __name__ == "__main__":
    sample_prompt = """
    I run a small bakery in Dhaka.
    I'm thinking about launching a weekly subscription for
    high-protein breakfast boxes aimed at office workers.

    I can invest BDT 50,000 and use my existing kitchen.
    I want to reach BDT 20,000 in monthly profit within 3 months.
    I haven't decided on pricing yet.
    """

    brief = parse_prompt(sample_prompt)
    print(brief.model_dump_json(indent=2))