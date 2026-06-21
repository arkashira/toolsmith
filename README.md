# Stripe Checkout

A Python project that integrates Stripe Checkout with a team-tier plan.

## Features

* Create a subscription record linked to the user account
* Send an email receipt via SendGrid
* Enable the unlimited ideas flag for team-tier users

## Usage

1. Create a `TeamTierPlan` object
2. Call the `upgrade_to_team_tier` method to upgrade a user to the team tier plan
3. Check the unlimited ideas flag using the `get_unlimited_ideas_flag` method
