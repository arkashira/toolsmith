import json
from dataclasses import dataclass
from enum import Enum
from typing import Dict

class PlanTier(str, Enum):
    TEAM_TIER = "team-tier"

@dataclass
class Subscription:
    user_id: int
    plan_tier: PlanTier

class StripeCheckout:
    def __init__(self, product_id: str):
        self.product_id = product_id
        self.subscriptions = {}

    def create_subscription(self, user_id: int, payment_method: str) -> Subscription:
        subscription = Subscription(user_id, PlanTier.TEAM_TIER)
        self.subscriptions[user_id] = subscription
        return subscription

    def get_subscription(self, user_id: int) -> Subscription:
        return self.subscriptions.get(user_id)

class SendGrid:
    def send_email(self, to: str, subject: str, body: str) -> None:
        print(f"Sending email to {to} with subject {subject} and body {body}")

class UnlimitedIdeasFlag:
    def __init__(self):
        self.enabled = False

    def enable(self) -> None:
        self.enabled = True

    def is_enabled(self) -> bool:
        return self.enabled

class TeamTierPlan:
    def __init__(self):
        self.stripe_checkout = StripeCheckout("team-tier")
        self.send_grid = SendGrid()
        self.unlimited_ideas_flag = UnlimitedIdeasFlag()

    def upgrade_to_team_tier(self, user_id: int, payment_method: str) -> None:
        subscription = self.stripe_checkout.create_subscription(user_id, payment_method)
        self.unlimited_ideas_flag.enable()
        self.send_grid.send_email("user@example.com", "Subscription Upgrade", "You have been upgraded to the team tier plan")

    def get_unlimited_ideas_flag(self) -> bool:
        return self.unlimited_ideas_flag.is_enabled()
