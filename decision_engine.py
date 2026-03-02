import pandas as pd


class TravelDecisionEngine:

    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)

    # -------------------------
    # NORMALIZATION
    # -------------------------
    def normalize(self, df, columns):
        norm_df = df.copy()

        for col in columns:
            min_val = df[col].min()
            max_val = df[col].max()

            if max_val - min_val == 0:
                norm_df[col] = 0.5
            else:
                norm_df[col] = (df[col] - min_val) / (max_val - min_val)

        return norm_df

    # -------------------------
    # INTERNAL SCORING (HIDDEN)
    # -------------------------
    def calculate_scores(self, df, weights):

        scoring_columns = [
            col for col in weights.keys()
            if col != "budget_score"
        ]

        norm_df = self.normalize(df, scoring_columns)
        norm_df["final_score"] = 0

        for col in scoring_columns:
            norm_df["final_score"] += norm_df[col] * weights[col]

        # Soft budget preference
        if weights.get("budget_score", 0) > 0:
            max_budget = df["avg_daily_budget"].max()
            min_budget = df["avg_daily_budget"].min()

            if max_budget - min_budget != 0:
                budget_norm = (
                    (max_budget - df["avg_daily_budget"])
                    / (max_budget - min_budget)
                )
                norm_df["final_score"] += budget_norm * weights["budget_score"]

        return norm_df.sort_values(by="final_score", ascending=False)

    # -------------------------
    # LOCATION FILTER
    # -------------------------
    def apply_location_filters(self, state=None, region=None):

        df = self.df.copy()

        if state:
            df = df[df["state"].str.lower() == state.lower()]
        elif region:
            df = df[df["region"].str.lower() == region.lower()]

        return df

    # -------------------------
    # HARD BUDGET FILTER
    # -------------------------
    def apply_budget_filter(self, df, budget_type, budget_value):

        if not budget_type or not budget_value:
            return df, None

        if budget_type == "max":
            filtered = df[df["avg_daily_budget"] <= budget_value]
            if filtered.empty:
                return None, f"No destinations under ₹{budget_value}."
            return filtered, None

        if budget_type == "min":
            filtered = df[df["avg_daily_budget"] >= budget_value]
            if filtered.empty:
                return None, f"No destinations above ₹{budget_value}."
            return filtered, None

        return df, None

    # -------------------------
    # NATURAL EXPLANATION
    # -------------------------
    def generate_natural_explanation(self, best, df, weights):

        explanation = f"🏆 Recommended: {best['destination']} ({best['state']})\n\n"

        explanation += "Why this destination stands out:\n"

        if weights.get("budget_score", 0) > 0:
            explanation += "• It is more budget-friendly compared to other options.\n"

        if best["safety_index"] >= df["safety_index"].mean():
            explanation += "• It has a stronger safety profile relative to similar destinations.\n"

        feature_columns = [
            "nature_score",
            "heritage_score",
            "nightlife_score",
            "adventure_score",
            "family_friendly_score"
        ]

        strongest = max(feature_columns, key=lambda x: best[x])
        feature_name = strongest.replace("_score", "").title()

        explanation += f"• It offers particularly strong {feature_name.lower()} experiences.\n"

        explanation += "• Overall, it provides a balanced mix of attractions and value."

        return explanation

    # -------------------------
    # NORMAL RECOMMENDATION
    # -------------------------
    def recommend(self,
                  weights,
                  state=None,
                  region=None,
                  budget_type=None,
                  budget_value=None):

        df = self.apply_location_filters(state, region)

        if df.empty:
            return None, ["No destinations found for this location."]

        df, budget_msg = self.apply_budget_filter(
            df,
            budget_type,
            budget_value
        )

        if df is None:
            return None, [budget_msg]

        ranked = self.calculate_scores(df, weights)
        best = ranked.iloc[0]

        explanation = self.generate_natural_explanation(best, df, weights)

        return ranked.head(5), [explanation]

    # -------------------------
    # COMPARISON MODE
    # -------------------------
    def compare_destinations(self,
                             destinations,
                             weights,
                             budget_type=None,
                             budget_value=None):

        df = self.df.copy()

        df = df[df["destination"].str.lower().isin(
            [d.lower() for d in destinations]
        )]

        if df.empty:
            return "The specified destinations were not found."

        df, budget_msg = self.apply_budget_filter(
            df,
            budget_type,
            budget_value
        )

        if df is None:
            return budget_msg

        ranked = self.calculate_scores(df, weights)

        best = ranked.iloc[0]
        other = ranked.iloc[1] if len(ranked) > 1 else None

        result = f"🏆 Better Choice: {best['destination']} ({best['state']})\n\n"

        result += "Why this is the better option:\n"

        if weights.get("budget_score", 0) > 0:
            result += "• It aligns better with your preference for lower cost.\n"

        elif weights.get("budget_score", 0) < 0:
            result += "• It aligns better with your preference for a higher budget experience.\n"

        if other is not None:
            if best["avg_daily_budget"] < other["avg_daily_budget"]:
                result += "• It is more affordable than the alternative.\n"

        result += "• It offers a stronger overall balance of experiences.\n"
        result += "• It provides better value considering safety and attractions."

        return result

    # -------------------------
    # SUGGEST ALTERNATIVES (RESTORED)
    # -------------------------
    def suggest_alternatives(self,
                             weights,
                             exclude_list,
                             state=None,
                             region=None):

        df = self.apply_location_filters(state, region)

        df = df[~df["destination"].str.lower().isin(
            [d.lower() for d in exclude_list]
        )]

        if df.empty:
            return pd.DataFrame()

        ranked = self.calculate_scores(df, weights)

        return ranked.head(3)