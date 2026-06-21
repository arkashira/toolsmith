from stripe_checkout import StripeCheckout, Subscription, PlanTier, TeamTierPlan, SendGrid, UnlimitedIdeasFlag

def test_create_subscription():
    stripe_checkout = StripeCheckout("team-tier")
    subscription = stripe_checkout.create_subscription(1, "payment_method")
    assert subscription.user_id == 1
    assert subscription.plan_tier == PlanTier.TEAM_TIER

def test_get_subscription():
    stripe_checkout = StripeCheckout("team-tier")
    stripe_checkout.create_subscription(1, "payment_method")
    subscription = stripe_checkout.get_subscription(1)
    assert subscription.user_id == 1
    assert subscription.plan_tier == PlanTier.TEAM_TIER

def test_upgrade_to_team_tier():
    team_tier_plan = TeamTierPlan()
    team_tier_plan.upgrade_to_team_tier(1, "payment_method")
    assert team_tier_plan.get_unlimited_ideas_flag() == True

def test_send_email():
    send_grid = SendGrid()
    send_grid.send_email("user@example.com", "Subject", "Body")
    # No assertion, just checking that the method runs without errors

def test_unlimited_ideas_flag():
    unlimited_ideas_flag = UnlimitedIdeasFlag()
    assert unlimited_ideas_flag.is_enabled() == False
    unlimited_ideas_flag.enable()
    assert unlimited_ideas_flag.is_enabled() == True
