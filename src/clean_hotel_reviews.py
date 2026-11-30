
import pandas as pd
from pathlib import Path
from collections import Counter
import re
import ast


# ==========================================
# 1. Project configuration
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA = (
    PROJECT_ROOT / "data" / "raw" / "Hotel_Reviews.csv"
)

OUTPUT_DATA = (
    PROJECT_ROOT / "data" / "processed"
    / "hotel_reviews_cleaned.csv"
)

OUTPUT_DATA.parent.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================
# 2. Load raw data
# ==========================================

df = pd.read_csv(RAW_DATA)

original_count = len(df)
duplicate_count = df.duplicated().sum()


# ==========================================
# 3. Initial data quality audit
# ==========================================

print("\n--- DATASET OVERVIEW ---")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isna().sum())

print("\n--- EXACT DUPLICATES ---")
print(duplicate_count)

print("\n--- REVIEW SCORE STATISTICS ---")
print(df["Reviewer_Score"].describe())


# ==========================================
# 4. Detailed data quality investigation
# ==========================================

duplicates = df[df.duplicated(keep=False)]

print("\n--- DUPLICATE INVESTIGATION ---")
print("Duplicate rows beyond first occurrence:",
      duplicate_count)
print("All rows involved in duplication:",
      len(duplicates))
print("Hotels affected:",
      duplicates["Hotel_Name"].nunique())

deduplicated = df.drop_duplicates()

print("\n--- DUPLICATE IMPACT ON KPIs ---")
print("Original average rating:",
      df["Reviewer_Score"].mean())
print("Deduplicated average rating:",
      deduplicated["Reviewer_Score"].mean())

print("Original low-rating share:",
      (df["Reviewer_Score"] < 7).mean())
print("Deduplicated low-rating share:",
      (deduplicated["Reviewer_Score"] < 7).mean())

print("\n--- HOTEL IDENTIFICATION ---")
print("Unique hotel names:",
      df["Hotel_Name"].nunique())

print("Unique hotel name and address combinations:",
      df[["Hotel_Name", "Hotel_Address"]]
      .drop_duplicates().shape[0])

missing_coordinates = df[
    df["lat"].isna() | df["lng"].isna()
]

print("\n--- MISSING COORDINATES ---")
print("Affected reviews:", len(missing_coordinates))
print("Affected hotels:",
      missing_coordinates["Hotel_Name"].nunique())

review_dates = pd.to_datetime(
    df["Review_Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

print("\n--- REVIEW DATE VALIDATION ---")
print("Earliest review:", review_dates.min())
print("Latest review:", review_dates.max())
print("Invalid dates:", review_dates.isna().sum())

print("\n--- REVIEW TEXT PLACEHOLDERS ---")

print("No negative feedback:",
      df["Negative_Review"]
      .str.strip().str.lower()
      .eq("no negative").sum())

print("No positive feedback:",
      df["Positive_Review"]
      .str.strip().str.lower()
      .eq("no positive").sum())

print("\n--- SAMPLE GUEST TAGS ---")

for tag in df["Tags"].head(10):
    print(tag)

# ==========================================
# 5. Data cleaning and feature engineering
# ==========================================

print("\n--- STARTING DATA CLEANING ---")

# Remove exact duplicate records
cleaned = df.drop_duplicates().copy()

# Standardize hotel information
cleaned["Hotel_Name"] = (
    cleaned["Hotel_Name"].str.strip()
)

cleaned["Hotel_Address"] = (
    cleaned["Hotel_Address"].str.strip()
)

# Create unique property identifier
cleaned["Hotel_ID"] = (
    cleaned["Hotel_Name"]
    + " | "
    + cleaned["Hotel_Address"]
)

# Convert review dates
cleaned["Review_Date"] = pd.to_datetime(
    cleaned["Review_Date"],
    format="%m/%d/%Y",
    errors="raise"
)

# Create date features
cleaned["Review_Year"] = (
    cleaned["Review_Date"].dt.year
)

cleaned["Review_Month"] = (
    cleaned["Review_Date"]
    .dt.to_period("M")
    .dt.to_timestamp()
)

# Standardize reviewer nationality
cleaned["Reviewer_Nationality"] = (
    cleaned["Reviewer_Nationality"].str.strip()
)

# Flag missing hotel coordinates
cleaned["Missing_Coordinates_Flag"] = (
    cleaned["lat"].isna()
    | cleaned["lng"].isna()
).astype(int)


# ==========================================
# 6. Review text preparation
# ==========================================

# Preserve original review text
cleaned["Negative_Review_Clean"] = (
    cleaned["Negative_Review"]
    .fillna("")
    .str.strip()
)

cleaned["Positive_Review_Clean"] = (
    cleaned["Positive_Review"]
    .fillna("")
    .str.strip()
)

# Remove original dataset placeholders
cleaned["Negative_Review_Clean"] = (
    cleaned["Negative_Review_Clean"].mask(
        cleaned["Negative_Review_Clean"]
        .str.lower().eq("no negative"),
        ""
    )
)

cleaned["Positive_Review_Clean"] = (
    cleaned["Positive_Review_Clean"].mask(
        cleaned["Positive_Review_Clean"]
        .str.lower().eq("no positive"),
        ""
    )
)

# Identify explicit no-complaint responses.
# Match entire responses only, not partial text.
NO_COMPLAINT_PATTERN = (
    r"^(?:nothing|nothing at all|nothing really|"
    r"nothing in particular|nothing to dislike|"
    r"nothing not to like|no complaints?|"
    r"no issues?|no negatives?|none|"
    r"n\s*/?\s*a|not applicable|"
    r"not a thing|perfect|liked everything|"
    r"couldn[\s']*t fault it|"
    r"everything was great|"
    r"everything was great could not improve|"
    r"i can[\s']*t think of anything|"
    r"can[\s']*t think of anything|"
    r"nothing i didn[\s']*t like|"
    r"nothing that stands out)[.!?\s]*$"
)

no_complaint_mask = (
    cleaned["Negative_Review_Clean"]
    .str.fullmatch(
        NO_COMPLAINT_PATTERN,
        case=False,
        na=False
    )
)

print("\n--- ADDITIONAL TEXT CLEANING ---")
print("Additional no-complaint responses:",
      no_complaint_mask.sum())

cleaned["Negative_Review_Clean"] = (
    cleaned["Negative_Review_Clean"].mask(
        no_complaint_mask,
        ""
    )
)

# Flag reviews containing feedback
cleaned["Has_Negative_Feedback"] = (
    cleaned["Negative_Review_Clean"].ne("")
).astype(int)

cleaned["Has_Positive_Feedback"] = (
    cleaned["Positive_Review_Clean"].ne("")
).astype(int)


# ==========================================
# 7. Guest satisfaction features
# ==========================================

# Low rating: score below 7
cleaned["Low_Rating_Flag"] = (
    cleaned["Reviewer_Score"] < 7
).astype(int)

# Rating categories
cleaned["Rating_Category"] = pd.cut(
    cleaned["Reviewer_Score"],
    bins=[0, 7, 9, float("inf")],
    labels=[
        "Low Rating",
        "Moderate Rating",
        "High Rating"
    ],
    right=False
)


# ==========================================
# 8. Core data validation
# ==========================================

assert len(cleaned) == original_count - duplicate_count

assert cleaned["Reviewer_Score"].between(
    0, 10
).all()

assert cleaned["Review_Date"].notna().all()

assert cleaned["Hotel_ID"].notna().all()

assert cleaned["Hotel_Name"].ne("").all()

assert cleaned["Hotel_Address"].ne("").all()

assert cleaned["Rating_Category"].notna().all()

print("\n--- CLEANING RESULTS ---")
print("Original rows:", original_count)
print("Cleaned rows:", len(cleaned))
print("Removed rows:", original_count - len(cleaned))
print("Total columns:", len(cleaned.columns))
print("Unique hotel IDs:", cleaned["Hotel_ID"].nunique())
print("Average rating:", cleaned["Reviewer_Score"].mean())
print("Low-rating share:", cleaned["Low_Rating_Flag"].mean())

print("\n--- RATING CATEGORIES ---")
print(cleaned["Rating_Category"].value_counts())

print("\n--- DATA VALIDATION ---")
print("All validation checks passed.")


# ==========================================
# 9. Guest segmentation
# ==========================================

print("\n--- STARTING GUEST SEGMENTATION ---")


def parse_tags(value):

    try:
        tags = ast.literal_eval(value)

        if not isinstance(tags, list):
            return []

        return [
            str(tag).strip()
            for tag in tags
        ]

    except (ValueError, SyntaxError, TypeError):
        return []


parsed_tags = cleaned["Tags"].apply(parse_tags)


def get_trip_purpose(tags):

    business = "Business trip" in tags
    leisure = "Leisure trip" in tags

    if business and leisure:
        return "Mixed"

    if business:
        return "Business"

    if leisure:
        return "Leisure"

    return "Unknown"


def get_traveler_type(tags):

    traveler_types = [
        "Couple",
        "Solo traveler",
        "Group",
        "Family with young children",
        "Family with older children",
        "Travelers with friends"
    ]

    matches = [
        tag for tag in traveler_types
        if tag in tags
    ]

    if len(matches) > 1:
        return "Multiple"

    if matches:
        return matches[0]

    return "Unknown"


def get_stay_nights(tags):

    for tag in tags:

        match = re.fullmatch(
            r"Stayed (\d+) nights?",
            tag,
            flags=re.IGNORECASE
        )

        if match:
            return int(match.group(1))

    return None


def get_room_type(tags):

    room_tags = [
        tag for tag in tags
        if re.search(
            r"\b(?:room|suite|apartment|studio|villa)\b",
            tag,
            flags=re.IGNORECASE
        )
    ]

    if len(room_tags) == 1:
        return room_tags[0]

    return "Unknown"


cleaned["Trip_Purpose"] = (
    parsed_tags.apply(get_trip_purpose)
)

cleaned["Traveler_Type"] = (
    parsed_tags.apply(get_traveler_type)
)

cleaned["Stay_Nights"] = (
    parsed_tags.apply(get_stay_nights)
    .astype("Int64")
)

cleaned["Room_Type"] = (
    parsed_tags.apply(get_room_type)
)

cleaned["Mobile_Submission"] = parsed_tags.apply(
    lambda tags: int(
        "Submitted from a mobile device" in tags
    )
)

cleaned["Tags_Parse_Failed"] = parsed_tags.apply(
    lambda tags: int(len(tags) == 0)
)


# ==========================================
# 10. Hotel geography
# ==========================================

cleaned["Hotel_Country"] = (
    cleaned["Hotel_Address"]
    .str.extract(
        r"(United Kingdom|Netherlands|France|"
        r"Spain|Italy|Austria)$",
        expand=False
    )
    .fillna("Unknown")
)


# ==========================================
# 11. Stay length categories
# ==========================================

cleaned["Stay_Length_Category"] = pd.cut(
    cleaned["Stay_Nights"],
    bins=[0, 1, 3, 7, float("inf")],
    labels=[
        "1 Night",
        "2-3 Nights",
        "4-7 Nights",
        "8+ Nights"
    ]
)

cleaned["Stay_Length_Category"] = (
    cleaned["Stay_Length_Category"]
    .cat.add_categories(["Unknown"])
    .fillna("Unknown")
)


# ==========================================
# 12. Guest segmentation audit
# ==========================================

print("\n--- TRIP PURPOSE ---")
print(cleaned["Trip_Purpose"].value_counts())

print("\n--- TRAVELER TYPES ---")
print(cleaned["Traveler_Type"].value_counts())

print("\n--- STAY LENGTH STATISTICS ---")
print(cleaned["Stay_Nights"].describe())

print("\n--- STAY LENGTH CATEGORIES ---")
print(cleaned["Stay_Length_Category"].value_counts())

print("\n--- TOP 15 ROOM TYPES ---")
print(cleaned["Room_Type"].value_counts().head(15))

print("\n--- HOTEL COUNTRIES ---")
print(cleaned["Hotel_Country"].value_counts())

print("\n--- TAG PARSING ---")
print("Empty or unparsed tag lists:",
      cleaned["Tags_Parse_Failed"].sum())

print("\n--- SEGMENTATION VALIDATION ---")

assert len(cleaned) == original_count - duplicate_count

assert cleaned["Stay_Nights"].dropna().gt(0).all()

print("Validation checks passed.")
print("Total analytical fields:", len(cleaned.columns))


# ==========================================
# 13. Guest feedback theme classification
# ==========================================

print("\n--- STARTING THEME CLASSIFICATION ---")

# Multi-label, rule-based topic classification.
# A match indicates a theme mention, not
# necessarily a confirmed complaint.

THEME_PATTERNS = {

    "Cleanliness": (
        r"\b(?:dirty|filthy|dusty|dust|stains?|stained|"
        r"mold|mould|mildew|unclean|cleanliness|"
        r"housekeeping|cleaning|cleaned|cleaner|clean|"
        r"unhygienic|hygiene|musty|smelly|"
        r"bad smell|unpleasant smell|"
        r"hair on|hair in|not tidy)\b"
    ),

    "Staff_Service": (
        r"\b(?:staff|rude|unhelpful|unfriendly|"
        r"receptionists?|reception|front\s*desk|"
        r"helpful|friendly|professional|"
        r"unprofessional|dismissive|arrogant|"
        r"unwelcoming|inattentive|impolite|"
        r"customer service|concierge|"
        r"poor service|service recovery|"
        r"understaffed|short staffed)\b"
    ),

    "Room_Comfort": (
        r"\b(?:beds?|bedding|bedrooms?|mattress(?:es)?|"
        r"pillows?|uncomfortable|comfortable|"
        r"cramped|tiny rooms?|small rooms?|"
        r"room size|size of the room|"
        r"rooms? (?:was|were|is|are) "
        r"(?:\w+ ){0,3}(?:small|tiny|dark|narrow)|"
        r"rooms? (?:too |very )?(?:small|tiny)|"
        r"lack of space|little space|"
        r"not enough space|not much space|"
        r"lighting|natural light|sunlight|"
        r"no windows?|room decor|furnishings)\b"
    ),

    "Noise": (
        r"\b(?:noise|noises|noisy|noisey|loud|"
        r"sound[\s-]?proof(?:ing)?|"
        r"sound insulation|thin walls|"
        r"walls (?:are|were) thin|quiet|"
        r"could hear|can hear|"
        r"kept us awake|woke us up|"
        r"door slamming|squeaky|"
        r"disturbed sleep)\b"
    ),

    "Maintenance": (
        r"\b(?:broken|damaged|damage|"
        r"leaks?|leaking|leakage|"
        r"maintenance|repairs?|repaired|"
        r"outdated|dated|worn out|"
        r"worn|shabby|tatty|run down|"
        r"not working|did not work|didn[\s']*t work|"
        r"out of order|faulty|chipped|"
        r"renovations?|renovated|"
        r"refurbishment|refurbished|"
        r"construction|building works?|"
        r"needs updating|peeling)\b"
    ),

    "Temperature": (
        r"\b(?:air[\s-]?conditioning|air conditioner|"
        r"air[\s-]?con|a[\s/]c|"
        r"heating|heaters?|"
        r"too hot|too cold|temperature|"
        r"freezing|overheated|"
        r"stuffy|ventilation|"
        r"room was cold|room was hot|"
        r"room was warm)\b"
    ),

    "Bathroom": (
        r"\b(?:bathrooms?|showers?|toilets?|"
        r"water pressure|hot water|"
        r"bathtubs?|bath|drainage|"
        r"drains?|sinks?|taps?|"
        r"faucets?|plumbing|"
        r"water flow|en suite)\b"
    ),

    "Food_Beverage": (
        r"\b(?:breakfast|restaurants?|food|"
        r"buffet|coffee|dinner|lunch|"
        r"room service|bars?|beer|"
        r"wine|cocktails?|meals?|"
        r"afternoon tea|croissants?|"
        r"dining|cafe|menu)\b"
    ),

    "Value_For_Money": (
        r"\b(?:expensive|overpriced|"
        r"value for money|prices?|pricey|"
        r"costs?|rip off|affordable|"
        r"over priced|not worth|"
        r"poor value|extra charges?|"
        r"hidden charges?|"
        r"additional cost|"
        r"nightly rate|room rate)\b"
    ),

    "Location_Access": (
        r"\b(?:location|parking|transport|"
        r"transportation|distance|metro|"
        r"subway|train station|bus stop|"
        r"walking distance|"
        r"far from|far away|"
        r"city cent(?:er|re)|"
        r"directions|gps|"
        r"commute|tram|tube station|"
        r"difficult to find)\b"
    ),

    "Technology": (
        r"\b(?:wi[\s-]?fi|internet|"
        r"television|tv|telly|"
        r"power sockets?|plug sockets?|"
        r"usb|phone signal|"
        r"mobile signal|wireless|"
        r"charging ports?|"
        r"remote control)\b"
    ),

    "Check_In_Out": (
        r"\b(?:check(?:ed|ing)?[\s-]?in|"
        r"check(?:ed|ing)?[\s-]?out|"
        r"early arrival|late departure|"
        r"room wasn[\s']*t ready|"
        r"room was not ready|"
        r"wait(?:ed|ing)? for (?:our |the )?room|"
        r"queue at reception|"
        r"wait(?:ed|ing)? at reception)\b"
    ),

    "Amenities": (
        r"\b(?:pool|gym|spa|sauna|"
        r"fitness center|fitness centre|"
        r"facilities|amenities|"
        r"sun loungers?|sun beds?|"
        r"exercise equipment|"
        r"executive lounge)\b"
    ),

    "In_Room_Amenities": (
        r"\b(?:kettles?|fridges?|refrigerators?|"
        r"mini[\s-]?bars?|toiletries|"
        r"bathrobes?|dressing gowns?|"
        r"slippers|hair[\s-]?dryers?|"
        r"ironing boards?|"
        r"room safe|bottled water|"
        r"tea[\s-]?making|"
        r"coffee[\s-]?making|"
        r"coffee machines?|"
        r"wardrobes?|hangers?|"
        r"mirrors?)\b"
    ),

    "Billing_Reservations": (
        r"\b(?:deposits?|refunds?|"
        r"overcharged|double charged|"
        r"incorrect charge|wrong charge|"
        r"credit card|invoices?|"
        r"billing|overbooked|overbooking|"
        r"booking error|booking mix up|"
        r"reservation error|"
        r"wrong room|"
        r"payment issues?|"
        r"charged twice|"
        r"booking was cancelled)\b"
    ),

    "Safety_Security": (
        r"\b(?:security|unsafe|"
        r"felt unsafe|felt vulnerable|"
        r"dangerous|fire alarms?|"
        r"fire escape|"
        r"safety locks?|door locks?|"
        r"stolen|theft|"
        r"unauthorized entry|"
        r"without knocking|"
        r"do not disturb|"
        r"privacy|not secure)\b"
    ),

    "Accessibility": (
        r"\b(?:elevators?|lifts?|"
        r"stairs?|staircases?|"
        r"wheelchair|disabled access|"
        r"mobility|accessibility|"
        r"step free|"
        r"steep steps|"
        r"physical access)\b"
    )
}


# Validate every regex before classification
for theme, pattern in THEME_PATTERNS.items():

    try:
        compiled_pattern = re.compile(
            pattern,
            flags=re.IGNORECASE
        )

        if compiled_pattern.groups != 0:
            raise ValueError(
                f"Unexpected capturing group in {theme}"
            )

    except re.error as error:
        raise ValueError(
            f"Invalid regex for {theme}: {error}"
        ) from error


print("All theme patterns validated successfully.")
print("Total service themes:", len(THEME_PATTERNS))


# Store generated column names
negative_theme_columns = []
positive_theme_columns = []

# Classify each theme separately
for theme, pattern in THEME_PATTERNS.items():

    print("Classifying:", theme, flush=True)

    negative_column = f"Negative_{theme}"
    positive_column = f"Positive_{theme}"

    cleaned[negative_column] = (
        cleaned["Negative_Review_Clean"]
        .str.contains(
            pattern,
            case=False,
            regex=True,
            na=False
        )
        .astype("int8")
    )

    cleaned[positive_column] = (
        cleaned["Positive_Review_Clean"]
        .str.contains(
            pattern,
            case=False,
            regex=True,
            na=False
        )
        .astype("int8")
    )

    negative_theme_columns.append(
        negative_column
    )

    positive_theme_columns.append(
        positive_column
    )


# ==========================================
# 14. Theme coverage
# ==========================================

cleaned["Negative_Theme_Count"] = (
    cleaned[negative_theme_columns].sum(axis=1)
)

cleaned["Positive_Theme_Count"] = (
    cleaned[positive_theme_columns].sum(axis=1)
)

cleaned["Unclassified_Negative_Feedback"] = (
    (cleaned["Has_Negative_Feedback"] == 1)
    & (cleaned["Negative_Theme_Count"] == 0)
).astype(int)

cleaned["Unclassified_Positive_Feedback"] = (
    (cleaned["Has_Positive_Feedback"] == 1)
    & (cleaned["Positive_Theme_Count"] == 0)
).astype(int)


# ==========================================
# 15. Theme impact analysis
# ==========================================

theme_results = []

for theme in THEME_PATTERNS:

    column = f"Negative_{theme}"

    mentioned_mask = cleaned[column].eq(1)

    mentioned = cleaned.loc[
        mentioned_mask,
        ["Reviewer_Score", "Low_Rating_Flag"]
    ]

    not_mentioned = cleaned.loc[
        ~mentioned_mask,
        "Reviewer_Score"
    ]

    theme_results.append({

        "Theme": theme,

        "Reviews_With_Theme": len(mentioned),

        "Frequency_Pct": (
            len(mentioned) / len(cleaned) * 100
        ),

        "Average_Rating": (
            mentioned["Reviewer_Score"].mean()
        ),

        "Low_Rating_Pct": (
            mentioned["Low_Rating_Flag"].mean() * 100
        ),

        "Rating_Gap": (
            mentioned["Reviewer_Score"].mean()
            - not_mentioned.mean()
        )
    })


theme_summary = pd.DataFrame(theme_results)

theme_summary = theme_summary.sort_values(
    "Reviews_With_Theme",
    ascending=False
)

print("\n--- NEGATIVE THEME ANALYSIS ---")

print(
    theme_summary.round(2).to_string(index=False)
)


# ==========================================
# 16. Positive feedback analysis
# ==========================================

print("\n--- POSITIVE THEME FREQUENCY ---")

print(
    cleaned[positive_theme_columns]
    .sum()
    .sort_values(ascending=False)
)


# ==========================================
# 17. Classification coverage and validation
# ==========================================

negative_feedback_count = (
    cleaned["Has_Negative_Feedback"].sum()
)

unclassified_count = (
    cleaned["Unclassified_Negative_Feedback"].sum()
)

coverage = (
    (1 - unclassified_count / negative_feedback_count)
    * 100
    if negative_feedback_count > 0
    else 0
)

positive_feedback_count = (
    cleaned["Has_Positive_Feedback"].sum()
)

unclassified_positive_count = (
    cleaned["Unclassified_Positive_Feedback"].sum()
)

positive_coverage = (
    (
        1 - unclassified_positive_count
        / positive_feedback_count
    ) * 100
    if positive_feedback_count > 0
    else 0
)

print("\n--- CLASSIFICATION COVERAGE ---")

print("Reviews containing negative feedback:",
      negative_feedback_count)

print("Classified negative feedback:",
      negative_feedback_count - unclassified_count)

print("Unclassified negative feedback:",
      unclassified_count)

print("Negative theme coverage:",
      round(coverage, 2), "%")

print("Reviews containing positive feedback:",
      positive_feedback_count)

print("Unclassified positive feedback:",
      unclassified_positive_count)

print("Positive theme coverage:",
      round(positive_coverage, 2), "%")


print("\n--- CLASSIFICATION VALIDATION ---")

assert len(cleaned) == original_count - duplicate_count

assert cleaned[
    negative_theme_columns + positive_theme_columns
].isin([0, 1]).all().all()

assert cleaned["Negative_Theme_Count"].between(
    0, len(THEME_PATTERNS)
).all()

assert cleaned["Positive_Theme_Count"].between(
    0, len(THEME_PATTERNS)
).all()

assert cleaned.loc[
    cleaned["Has_Negative_Feedback"] == 0,
    "Negative_Theme_Count"
].eq(0).all()

assert cleaned.loc[
    cleaned["Has_Positive_Feedback"] == 0,
    "Positive_Theme_Count"
].eq(0).all()

assert cleaned["Low_Rating_Flag"].sum() == (
    deduplicated["Reviewer_Score"] < 7
).sum()

assert len(cleaned.columns) == (
    35 + 2 * len(THEME_PATTERNS) + 4
)

print("All validation checks passed.")
print("Total analytical fields:", len(cleaned.columns))


# ==========================================
# 18. Classification quality review
# ==========================================

print("\n--- CLASSIFICATION QUALITY REVIEW ---")

unclassified_population = cleaned.loc[
    cleaned["Unclassified_Negative_Feedback"] == 1,
    [
        "Hotel_Name",
        "Reviewer_Score",
        "Negative_Review_Clean"
    ]
]

unclassified_sample = (
    unclassified_population.sample(
        n=min(200, len(unclassified_population)),
        random_state=42
    ).copy()
)

unclassified_sample["Assigned_Theme"] = (
    "Unclassified"
)

matched_samples = []

for theme in THEME_PATTERNS:

    column = f"Negative_{theme}"

    matching = cleaned.loc[
        cleaned[column] == 1,
        [
            "Hotel_Name",
            "Reviewer_Score",
            "Negative_Review_Clean"
        ]
    ]

    sample = matching.sample(
        n=min(30, len(matching)),
        random_state=42
    ).copy()

    sample["Assigned_Theme"] = theme

    matched_samples.append(sample)


quality_review = pd.concat(
    [unclassified_sample] + matched_samples,
    ignore_index=True
)

quality_review["Correct_Theme"] = ""
quality_review["Classification_Correct"] = ""
quality_review["Reviewer_Notes"] = ""

# Use a new filename to preserve the first sample
quality_review_path = (
    OUTPUT_DATA.parent
    / "classification_quality_review_v2.csv"
)

quality_review.to_csv(
    quality_review_path,
    index=False,
    encoding="utf-8-sig"
)

print("Unclassified sample:",
      len(unclassified_sample))

print("Matched sample:",
      sum(len(sample) for sample in matched_samples))

print("Total validation sample:",
      len(quality_review))

print("Quality review saved to:",
      quality_review_path)


# ==========================================
# 19. Unclassified feedback investigation
# ==========================================

stop_words = set("""
the a an and or but is was were are be been
being to of in on at for with from as it
its this that these those i we you they he
she my our your their me us them had have
has not no very really too so just would
could should can did do does there here
all some any much more than only also
hotel room rooms stay stayed
""".split())

unclassified_text = cleaned.loc[
    cleaned["Unclassified_Negative_Feedback"] == 1,
    "Negative_Review_Clean"
]

word_counts = Counter()

for review in unclassified_text:

    words = re.findall(
        r"\b[a-z]{3,}\b",
        review.lower()
    )

    word_counts.update(
        word for word in words
        if word not in stop_words
    )

print("\n--- COMMON UNCLASSIFIED WORDS ---")

for word, count in word_counts.most_common(40):
    print(f"{word}: {count:,}")


# ==========================================
# 20. Export theme analysis summary
# ==========================================

theme_summary_path = (
    OUTPUT_DATA.parent
    / "theme_analysis_summary.csv"
)

theme_summary.to_csv(
    theme_summary_path,
    index=False,
    encoding="utf-8-sig"
)

print("\n--- THEME SUMMARY EXPORT ---")
print("Theme summary saved to:", theme_summary_path)


# ==========================================
# 21. Final pipeline summary
# ==========================================

print("\n" + "=" * 55)
print("HOTEL GUEST EXPERIENCE INTELLIGENCE")
print("DATA PREPARATION SUMMARY")
print("=" * 55)

print("Original records:", f"{original_count:,}")
print("Cleaned records:", f"{len(cleaned):,}")
print("Duplicates removed:", f"{duplicate_count:,}")

print("Unique hotels:",
      f"{cleaned['Hotel_ID'].nunique():,}")

print("Countries:",
      cleaned["Hotel_Country"].nunique())

print("Average guest rating:",
      round(cleaned["Reviewer_Score"].mean(), 4))

print("Low-rated reviews:",
      f"{cleaned['Low_Rating_Flag'].sum():,}")

print("Low-rating share:",
      round(cleaned["Low_Rating_Flag"].mean() * 100, 4),
      "%")

print("Service themes:", len(THEME_PATTERNS))

print("Negative theme coverage:",
      round(coverage, 2), "%")

print("Positive theme coverage:",
      round(positive_coverage, 2), "%")

print("Total analytical fields:",
      len(cleaned.columns))

print("Data validation: PASSED")

print("=" * 55)


# ==========================================
# 22. Final Tableau dataset export
# ==========================================

print("\n--- EXPORTING TABLEAU DATASET ---")

# Ensure the output directory exists
OUTPUT_DATA.parent.mkdir(
    parents=True,
    exist_ok=True
)

# Export the final cleaned dataset
cleaned.to_csv(
    OUTPUT_DATA,
    index=False,
    encoding="utf-8-sig",
    date_format="%Y-%m-%d"
)

# Verify the exported dataset
exported = pd.read_csv(
    OUTPUT_DATA,
    usecols=[
        "Hotel_ID",
        "Reviewer_Score",
        "Low_Rating_Flag"
    ]
)

assert len(exported) == len(cleaned)

assert exported["Hotel_ID"].nunique() == (
    cleaned["Hotel_ID"].nunique()
)

assert exported["Low_Rating_Flag"].sum() == (
    cleaned["Low_Rating_Flag"].sum()
)

assert abs(
    exported["Reviewer_Score"].mean()
    - cleaned["Reviewer_Score"].mean()
) < 0.000001

# Calculate output file size
file_size_mb = (
    OUTPUT_DATA.stat().st_size / (1024 ** 2)
)

print("\n--- FINAL EXPORT VALIDATION ---")

print("Exported rows:", f"{len(exported):,}")
print("Exported columns:", len(cleaned.columns))
print("Unique hotels:", exported["Hotel_ID"].nunique())
print("File size:", round(file_size_mb, 2), "MB")
print("Export location:", OUTPUT_DATA)
print("Export validation: PASSED")

print("\nPipeline completed successfully.")
print("Dataset is ready for Tableau.")
