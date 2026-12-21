"""The 8 prospectus questions (each answerable from one paragraph) and 2 the prospectus does not cover.

`snippet` is a phrase that appears in exactly one chunk; it defines the expected chunk by hand-checkable text.
"""
QUESTIONS = [
    ("How much is the one-time registration fee?", "registration fee is Rs 500 and it is paid only once"),
    ("What is the monthly fee for the Science Booster course?", "monthly fee is Rs 2,500"),
    ("What time does the evening batch run?", "6:00 PM to 8:00 PM"),
    ("How much refund do I get if I withdraw between day 8 and day 15?", "between day 8 and day 15, 50 percent"),
    ("When is the parent-teacher meeting held?", "A parent-teacher meeting is held on the last Saturday"),
    ("What documents must I submit for admission?", "two passport size photographs"),
    ("Does the Academy provide a hostel?", "does not provide hostel or transport"),
    ("What discount does a family with a sibling enrolled get?", "10 percent discount on the total fee"),
]

NOT_COVERED = [
    "Do you offer a coding or computer science course?",
    "What is the monthly fee for a Class 11 Physics course?",
]
