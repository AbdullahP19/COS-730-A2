import random


class UI:
    def submit(self, data):
        print("[UI] submit(data)")
        controller = SubmissionController()
        return controller.submit(data)




class SubmissionController:
    def submit(self, data):
        print("[SubmissionController] submit(data)")

        validator = Validator()
        is_valid = validator.validateFormat(data)

        if not is_valid:
            print("[SubmissionController] return error")
            return "Invalid submission"

        db = Database()
        db.saveSubmission(data)

        reviewer_manager = ReviewerManager()
        reviewers = reviewer_manager.getAvailableReviewers()

        # assign reviewers (loop)
        filtered_reviewers = reviewer_manager.filterConflicts(reviewers)
        filtered_reviewers = reviewer_manager.checkWorkload(filtered_reviewers)

        for reviewer in filtered_reviewers:
            reviewer_manager.assignReviewer(reviewer, data)

        # start evaluation
        evaluation_manager = EvaluationManager()
        decision = evaluation_manager.startEvaluation(filtered_reviewers, data)

        notification_service = NotificationService()
        notification_service.sendNotification(decision)

        return decision




class Validator:
    def validateFormat(self, data):
        print("[Validator] validateFormat(data)")
        # simulate valid/invalid
        return True if data else False





class Database:
    def saveSubmission(self, data):
        print("[Database] saveSubmission(data)")
        print("[Database] confirmation")

    def fetchReviewers(self):
        print("[Database] fetchReviewers()")
        return ["R1", "R2", "R3"]

    def saveScore(self, reviewer, score):
        print(f"[Database] saveScore({reviewer}, {score})")




class ReviewerManager:
    def getAvailableReviewers(self):
        print("[ReviewerManager] getAvailableReviewers()")
        db = Database()
        reviewers = db.fetchReviewers()
        print("[ReviewerManager] reviewerList =", reviewers)
        return reviewers

    def filterConflicts(self, reviewers):
        print("[ReviewerManager] filterConflicts(reviewers)")
        return reviewers  # no real filtering (baseline)

    def checkWorkload(self, reviewers):
        print("[ReviewerManager] checkWorkload(reviewers)")
        return reviewers  # no real filtering (baseline)

    def assignReviewer(self, reviewer, data):
        print(f"[ReviewerManager] assignReviewer({reviewer})")





class Reviewer:
    def submitScore(self):
        score = random.randint(1, 10)
        print(f"[Reviewer] submitScore() -> {score}")
        return score





class EvaluationManager:
    def startEvaluation(self, reviewers, data):
        print("[EvaluationManager] startEvaluation()")

        db = Database()
        scores = []

        # loop for each reviewer
        for r in reviewers:
            reviewer = Reviewer()
            score = reviewer.submitScore()
            db.saveScore(r, score)
            scores.append(score)

        avg = self.calculateAverage(scores)
        consensus = self.checkConsensus(scores)
        decision = self.applyRules(avg, consensus)

        return decision

    def calculateAverage(self, scores):
        print("[EvaluationManager] calculateAverage()")
        return sum(scores) / len(scores)

    def checkConsensus(self, scores):
        print("[EvaluationManager] checkConsensus()")
        return len(set(scores)) <= 2  # fake consensus rule

    def applyRules(self, avg, consensus):
        print("[EvaluationManager] applyRules()")

        if avg >= 7 and consensus:
            print("[EvaluationManager] accepted")
            return "accepted"
        elif avg < 4:
            print("[EvaluationManager] rejected")
            return "rejected"
        else:
            print("[EvaluationManager] revision")
            return "revision"





class NotificationService:
    def sendNotification(self, decision):
        print("[NotificationService] sendNotification()")

        if decision == "accepted":
            self.notifyAcceptance()
        elif decision == "rejected":
            self.notifyRejection()
        else:
            self.notifyRevision()

    def notifyAcceptance(self):
        print("[NotificationService] notifyAcceptance()")

    def notifyRejection(self):
        print("[NotificationService] notifyRejection()")

    def notifyRevision(self):
        print("[NotificationService] notifyRevision()")




class Researcher:
    def submitResearchOutput(self, data):
        print("[Researcher] submitResearchOutput(data)")
        ui = UI()
        return ui.submit(data)





if __name__ == "__main__":
    researcher = Researcher()
    result = researcher.submitResearchOutput("My Research Paper")

    print("\nFinal Decision:", result)