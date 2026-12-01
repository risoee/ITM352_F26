# Save the dictionary of quiz questions to a JSON file 
import json

questions = {
    "What is Phil Dunphy's job?": {
        "answers": [
            "Real estate agent",
            "Lawyer",
            "Doctor",
            "Teacher"
        ],
        "explanation": "Phil Dunphy works as a real estate agent, helping people buy and sell homes."
    },
    "What is the name of Jay's dog?": {
        "answers": [
            "Stella",
            "Lily",
            "Daisy",
            "Luna"
        ],
        "explanation": "Stella is Jay and Gloria's French bulldog. Jay eventually becomes very attached to her."
    },
    "Who is Gloria's son?": {
        "answers": [
            "Manny",
            "Luke",
            "Mitchell",
            "Cameron"
        ],
        "explanation": "Manny Delgado is Gloria's son from her previous marriage to Javier Delgado."
    },
    "What instrument does Manny enjoy playing?": {
        "answers": [
            "Piano",
            "Drums",
            "Violin",
            "Guitar"
        ],
        "explanation": "Manny enjoys playing the piano and is interested in music and the arts."
    },
    "What is the name of Mitchell and Cameron's daughter?": {
        "answers": [
            "Lily",
            "Alex",
            "Haley",
            "Claire"
        ],
        "explanation": "Mitchell and Cameron adopt Lily, their daughter, from Vietnam in the first episode of the series."
    },
    "What is Claire Dunphy's maiden name?": {
        "answers": [
            "Pritchett",
            "Tucker",
            "Delgado",
            "Marshall"
        ],
        "explanation": "Claire's maiden name is Pritchett because she is Jay Pritchett's daughter. She uses the surname Dunphy after marrying Phil."
    }
}
filename = "quiz_questions.json"

# Open the file in write mode and save the dictionary as JSON
with open(filename, "w") as file:
    json.dump(questions, file, indent=2)

print(f"Quiz questions saved to {filename}")