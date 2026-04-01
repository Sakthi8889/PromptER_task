def prompt1(data):
    return f"""
    Examine the dataset:
    {data}

    Provide key observations, column types, and missing values.
    """


def prompt2(data):
    return f"""
    You are a Data Consultant.

    Analyze:
    {data}

    Give statistics, trends, relationships, issues, and 3 insights.
    """


def prompt3(data):
    return f"""
    Analyze step by step:

    {data}

    1. Columns & types
    2. Missing values
    3. Distribution
    4. Outliers
    5. Final insights
    """


def prompt4(data):
    return f"""
    Design a data workflow for:

    {data}

    Steps:
    - Collection
    - Cleaning
    - Analysis
    - Feature creation
    - Modeling

    Add summary.
    """


def prompt5(data):
    return f"""
    Suggest dataset cleaning steps.

    {data}

    Conditions:
    - Bullet points
    - Under 250 words
    - High/Medium/Low priority
    """


def prompt6(data):
    example = [{"x": 10}, {"x": None}]

    return f"""
    Example:
    {example}

    Now analyze:
    {data}

    Give similar format insights.
    """