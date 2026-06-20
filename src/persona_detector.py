def persona_detector(query):

    query = query.lower()

    Technical_Expert = [
        "api",
        "logs",
        "authentication",
        "error",
        "configuration"
    ]

    Frustrated_User = [
        "frustrated",
        "angry",
        "nothing works",
        "urgent",
        "tried everything"
    ]

    Business_Executive = [
        "impact",
        "operations",
        "revenue",
        "business",
        "timeline"
    ]

    tech_score = 0
    frustrated_score = 0
    business_score = 0

    # Count Technical matches
    for keyword in Technical_Expert:
        if keyword in query:
            tech_score += 1

    # Count Frustrated matches
    for keyword in Frustrated_User:
        if keyword in query:
            frustrated_score += 1

    # Count Business matches
    for keyword in Business_Executive:
        if keyword in query:
            business_score += 1

    print("Technical:", tech_score)
    print("Frustrated:", frustrated_score)
    print("Business:", business_score)

    highest = max(
        tech_score,
        frustrated_score,
        business_score
    )

    if highest == 0:
        return "Unknown"

    personas = []

    if tech_score == highest:
        personas.append("Technical Expert")

    if frustrated_score == highest:
        personas.append("Frustrated User")

    if business_score == highest:
        personas.append("Business Executive")

    if len(personas) == 1:
        return personas[0]

    return "Mixed Persona: " + ", ".join(personas)


query = input("Enter query: ")
print(persona_detector(query))
