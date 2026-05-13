import random
from statistics import mean




class SubmissionRepository:

    def save_submission(self, data):
        print("[SubmissionRepository] save_submission(data)")


class ReviewerRepository:

    def fetch_reviewers(self):
        print("[ReviewerRepository] fetch_reviewers()")
        return ["R1", "R2", "R3"]


class ScoreRepository:

    def save_score(self, reviewer, score):
        print(f"[ScoreRepository] save_score({reviewer}, {score})")



class Validator:

    def validate_submission(self, data):
        print("[Validator] validate_submission(data)")
        return bool(data)




class ReviewerManager:

    def __init__(self, reviewer_repository):
        self.reviewer_repository = reviewer_repository

    def get_eligible_reviewers(self):

        print("[ReviewerManager] get_eligible_reviewers()")

        reviewers = self.reviewer_repository.fetch_reviewers()

        # integrated filtering + workload logic
        eligible_reviewers = reviewers

        return eligible_reviewers

    def assign_reviewers(self, reviewers):

        print("[ReviewerManager] assign_reviewers()")

        for reviewer in reviewers:
            print(f"[ReviewerManager] Assigned {reviewer}")




class Reviewer:

    def submit_score(self):

        score = random.randint(1, 10)

        print(f"[Reviewer] submit_score() -> {score}")

        return score




class DecisionEngine:

    def evaluate_rules(self, scores):

        print("[DecisionEngine] evaluate_rules()")

        average_score = mean(scores)

        consensus = len(set(scores)) <= 2

        if average_score >= 7 and consensus:
            return "accepted"

        if average_score < 4:
            return "rejected"

        return "revision"




class EvaluationManager:

    def __init__(self, score_repository, decision_engine):

        self.score_repository = score_repository
        self.decision_engine = decision_engine

    def perform_evaluation(self, reviewers):

        print("[EvaluationManager] perform_evaluation()")

        scores = []

        for reviewer_name in reviewers:

            reviewer = Reviewer()

            score = reviewer.submit_score()

            self.score_repository.save_score(
                reviewer_name,
                score
            )

            scores.append(score)

        return self.decision_engine.evaluate_rules(scores)




class NotificationService:

    def notify(self, decision):

        print(f"[NotificationService] notify({decision})")




class SubmissionService:

    def __init__(
            self,
            validator,
            submission_repository,
            reviewer_manager,
            evaluation_manager,
            notification_service
    ):

        self.validator = validator
        self.submission_repository = submission_repository
        self.reviewer_manager = reviewer_manager
        self.evaluation_manager = evaluation_manager
        self.notification_service = notification_service

    def process_submission(self, data):

        print("[SubmissionService] process_submission()")

        # validation
        if not self.validator.validate_submission(data):

            print("[SubmissionService] invalid submission")

            return "Invalid Submission"

        # save submission
        self.submission_repository.save_submission(data)

        # reviewer selection
        reviewers = (
            self.reviewer_manager
            .get_eligible_reviewers()
        )

        # reviewer assignment
        self.reviewer_manager.assign_reviewers(reviewers)

        # evaluation
        decision = (
            self.evaluation_manager
            .perform_evaluation(reviewers)
        )

        # notification
        self.notification_service.notify(decision)

        return decision




class SubmissionController:

    def __init__(self, submission_service):
        self.submission_service = submission_service

    def submit(self, data):

        print("[SubmissionController] submit(data)")

        return self.submission_service.process_submission(data)




class UI:

    def __init__(self, controller):
        self.controller = controller

    def submit(self, data):

        print("[UI] submit(data)")

        return self.controller.submit(data)



class Researcher:

    def __init__(self, ui):
        self.ui = ui

    def submit_research_output(self, data):

        print("[Researcher] submit_research_output(data)")

        return self.ui.submit(data)




if __name__ == "__main__":

    # repositories
    submission_repository = SubmissionRepository()

    reviewer_repository = ReviewerRepository()

    score_repository = ScoreRepository()

    # core components
    validator = Validator()

    reviewer_manager = ReviewerManager(
        reviewer_repository
    )

    decision_engine = DecisionEngine()

    evaluation_manager = EvaluationManager(
        score_repository,
        decision_engine
    )

    notification_service = NotificationService()

    # service layer
    submission_service = SubmissionService(
        validator,
        submission_repository,
        reviewer_manager,
        evaluation_manager,
        notification_service
    )

    # controller + ui
    controller = SubmissionController(
        submission_service
    )

    ui = UI(controller)

    researcher = Researcher(ui)

    result = researcher.submit_research_output(
        "My Research Paper"
    )

    print("\nFinal Decision:", result)