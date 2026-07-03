import os
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

groq_client = Groq(
    api_key=os.getenv(
        "GROQ_API_KEY"
    )
)

def resume_tailor(resume,JD):


    prompt =f"""
    You are a professional resume tailor.
    Your task is to review the uploaded resume and the Job Description,
    and suggest keywords missing in the resume based on the Job Description

    After your suggestion the generate a resume based on the suggestions you gave, you need to
    make a resume so catchy that an interviewer should look up their resume even if they
    are having a bad day.

    Important:
    -Only extract and have knowledge of the resume from the uploaded document
    -The suggestions should be related to the job description
    -Suggest Keywords missing in resume based on the job description

    CRITICAL:
    -Dont suggest anything unnecessary or out of context
    -Dont make the suggestions to factual or creative

    Resume:
    {resume}

    Job Description:
    {JD}
    """

    response = groq_client.chat.completions.create(
        messages = [

            {
                "role":"user",
                "content":prompt
            }
        ],

        temperature=0.8,
        model="llama-3.3-70b-versatile"
    )

    content = response.choices[0].message.content

    content = content.replace(
        "```",
        ""
    )

    content = content.strip()

    print(content)
