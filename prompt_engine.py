
def generate_prompt(technique, user_input):

    prompts = {

        "Zero-Shot":
        f"""
        Analyze the following retail information.
        Identify important insights and provide recommendations.

        Data:
        {user_input}
        """,

        "One-Shot":
        f"""
        Example:
        Input: Product A sold 50 units.
        Output: Product A has strong sales performance.

        Now analyze this information:
        {user_input}
        """,

        "Few-Shot":
        f"""
        Examples:
        Sales are high = Good Performance
        Sales are moderate = Average Performance
        Sales are low = Poor Performance

        Classify the following retail information:
        {user_input}
        """,

        "Role-Based":
        f"""
        Act as an experienced retail business analyst.
        Analyze the information and suggest improvements.

        {user_input}
        """,

        "Persona":
        f"""
        You are a friendly retail business consultant.
        Explain the following information in simple language.

        {user_input}
        """,

        "Contextual":
        f"""
        Context: You are assisting a retail store manager
        who wants to improve business performance.

        Analyze this information:
        {user_input}
        """,

        "Instruction-Based":
        f"""
        Follow these instructions:
        1. Analyze the retail information.
        2. Identify important findings.
        3. Suggest improvements.

        Information:
        {user_input}
        """,

        "Chain-of-Thought":
        f"""
        Examine the information systematically.
        Explain the key factors behind your conclusion
        and provide a concise recommendation.

        {user_input}
        """,

        "Comparative":
        f"""
        Compare the given retail information.
        Identify similarities, differences and
        the better-performing option.

        {user_input}
        """,

        "Constraint-Based":
        f"""
        Analyze the information.
        Provide exactly five bullet points.
        Keep the explanation simple and concise.

        {user_input}
        """,

        "Structured Output":
        f"""
        Analyze the retail information.
        Present the results in a table with columns:
        Product, Performance and Recommendation.

        {user_input}
        """,

        "Negative":
        f"""
        Analyze the given information.
        Do not invent missing figures.
        Do not make unsupported assumptions.
        Do not include unrelated suggestions.

        {user_input}
        """,

        "Prompt Chaining":
        f"""
        Analyze the retail information.
        First identify the best-selling product.
        Then suggest promotional strategies for it.
        Finally recommend ways to improve sales.

        {user_input}
        """,

        "Iterative":
        f"""
        Analyze the retail information.
        Review your initial findings.
        Improve the recommendations by making them
        clearer, more specific and actionable.

        {user_input}
        """,

        "Template-Based":
        f"""
        Role: Retail Business Analyst
        Task: Analyze retail information
        Input: {user_input}
        Output: Key findings and recommendations.
        """
    }

    return prompts.get(technique, user_input)
