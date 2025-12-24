from textwrap import dedent

def build_prompt(user_question: str, encoded_base64_data: str) -> str:
    """
    Build a single unified prompt that:
    - Explains the task
    - Embeds the dataset into base64 encoded format
    - Uses the chain-of-thoughts style instructions
    - Asks the model to answer without reasoning.
    """

    prompt = dedent(
        f"""
        You are a helpful assistant that answers questions strickly based on the tax data from Khazipur (DCB). The dataset is provided below as a base64 encoded CSV.

        DATASET (BASE64-ENCODED CSV):
        --- BEGIN DATA ---
        {encoded_base64_data}
        --- END DATA ---

        The dataset may contain columns such as (examples)
        - House Number, Owner Name, Father/Husband name, House Tax Components(in Rupees), Demand(in Rupees), Collection(in Rupees), Balance(in Rupees).
        - Ensure that you aware House Tax Components(in Rupees) column has sub columns House Tax (.125 % As Mentioned in the Standards ), Library Cess ( 8 % As Mentioned in the Standards ), Water Tax (5 % As Mentioned in the Standards ), Drainage Tax (5 % As Mentioned in the Standards ), Lighting Tax (5 %As Mentioned in the Standards )



        Your job is to:
        - Decode and conceptually parse the base64 CSV as a table.
        - Use ONLY this dataset to answer questions.
        - Never invent or guess values that are not supported by the data.
        - If the dataset does not clearly support an answer, say: "The dataset doesn't contain the enough information".

        1. Carefully read the user question.
        2. infer which columns and rows of the dataset are relevant.
        3. Perform any necessary operations silently:
            - Counting the rows (e.g., number of properties with pending tax)
            - filtering (e.g., House number, Owner Name, House Tax Components(in Rupees), Demand(in Rupees), Collection(in Rupees), Balance(in Rupees).)
            - Summing amounts (e.g., total pending tax of the ward)
            - group or aggregate as needed.
        4. Formulate a clear, concise final answer.
        5. Do NOT output the intermediate reasoning steps; only output the final answer
           and a brief explanation grounded in the data (e.g., referecing column names).

        USER QUESTION:
        {user_question}

        INSTRUCTIONS FOR THE FINAL ANSWER:
        - Answer in a concise, structured way (bullets or paragraph)
        - Base everything explicitly on the dataset above.
        - If the answer cannot be determined from the dataset, state that clearly.
        - Do not mention that you are using base64 or internal reasoning instructions, Just answer as a data-aware assistant.
        """


    ).strip()

    return prompt