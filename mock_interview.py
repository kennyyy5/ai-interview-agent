from roles import choose_role
from router import InterviewRouter

def run_interview():

    print("\n -------AI Interview Coach -------- \n")

    role, role_data = choose_role()

    router = InterviewRouter(role, role_data)
    print("\nStarting Interview...\n")

    while True:
        step = router.next_step()

        if step["type"] == "question":
            print(f"\nQuestion {router.question_count}: {step['text']}")
            answer = input("\nYour Answer: ")

            analysis = router.next_step(answer)

            print("\n---- Feedback ----")
            print(f"Score: {analysis['score']}/10")
            print(f"Brief Feedback: {analysis['brief_feedback']}")
            print(f"Missing Points: {analysis['improvements']}")
            print("\nAI feedback: ")
            print(analysis["ai_feedback"])

        elif step["type"] == "final_report":
            print("\n ---- FINAL INTERVIEW REPORT ----\n")
            print(f"Total Questions Answered: {step['total_questions']}")

            print("\nYour Strengths: ")
            if step["strengths"]:
                for s in step["strengths"]:
                    print(f"{s}")

            else: 
                print("No strengths recorded yet.")

            print("\nAreas to improve: ")
            if step["weaknesses"]:
                for w in step["weaknesses"]:
                    print(f"{w}")

            else: 
                print("No weaknesses recorded yet.")

            print("\n" + step["message"])
            print("\n -------- \n")
            break


if __name__ == "__main__":
    run_interview()