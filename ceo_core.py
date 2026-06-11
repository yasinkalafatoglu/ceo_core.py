def ceo_core(risk, revenue, users):
    score = revenue + (users / 1000) - (risk * 0.8)

    if score > 120:
        return "SCALE 🚀"
    elif score > 70:
        return "HOLD ⚖️"
    else:
        return "REDUCE ⚠️"
initial commit - CEO CORE
