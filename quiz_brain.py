class QuizBrain:
    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list
        self.score = 0

    def still_has_q(
        self,
    ):
        return self.question_number < len(self.question_list)

    def check_answer(self, user_answer, actual_answer):
        if user_answer.lower() == actual_answer.lower():
            print("you got it right")
            self.score += 1

        else:
            print("wrong answer")

        print(f"correct answer is :{actual_answer}")
        print(f"your score is {self.score}/{self.question_number}")
        print("\n" * 4)

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(
            f"q.{self.question_number} {current_question.text}(True/false)"
        ).lower()
        self.check_answer(user_answer, current_question.answer)


