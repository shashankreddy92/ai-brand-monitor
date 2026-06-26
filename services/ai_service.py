def summarize_articles(articles):

    if not articles:
        return "No articles found."

    summary = "Today's media coverage includes:\n\n"

    for article in articles[:5]:

        title = article.get("title")

        if title:
            summary += f"• {title}\n"

    return summary