from typing import Dict, Tuple, List
import math


class NearestNeighbourRecommender:
    """Simple nearest-neighbor outfit recommender based on color and tag similarity."""

    def __init__(self, inventory: Dict):
        """Accepts an inventory dict of {id: InventoryItem}."""
        self.inventory = inventory

    def recommend(self, occasion: str = None, n_suggestions: int = 3) -> List[Dict]:
        """Recommend outfits using nearest-neighbor over color tags.

        Returns a list of outfit suggestions, each a list of item dicts.
        """
        if not self.inventory:
            return []

        items = list(self.inventory.values())
        suggestions = []

        # Create outfit combinations (top + bottom or just one item)
        outfits = self._generate_outfits(items)

        # Score each outfit based on color harmony
        scored = [(self._score_outfit(outfit, occasion), outfit) for outfit in outfits]
        scored.sort(key=lambda x: -x[0])

        # Return top-n
        for score, outfit in scored[:n_suggestions]:
            suggestions.append({"score": score, "outfit": [item.to_dict() for item in outfit]})

        return suggestions

    def _generate_outfits(self, items: List) -> List[List]:
        """Generate simple outfit combinations."""
        outfits = []
        # single-item outfits (e.g., a dress)
        for item in items:
            if item.category in ("dress", "jacket"):
                outfits.append([item])
        # top + bottom combos
        tops = [i for i in items if i.category in ("top", "jacket")]
        bottoms = [i for i in items if i.category in ("bottom",)]
        for top in tops:
            for bottom in bottoms:
                outfits.append([top, bottom])
        # fallback: just the first item if no outfits
        if not outfits and items:
            outfits.append([items[0]])
        return outfits

    def _score_outfit(self, outfit: List, occasion: str = None) -> float:
        """Score an outfit on color harmony and occasion fit."""
        if not outfit:
            return 0.0

        score = 0.0

        # Color harmony score
        if len(outfit) == 1:
            score += 0.5  # single items get a base score
        else:
            # simple heuristic: complementary or matching colors are better
            colors = [getattr(item, "color", "unknown") for item in outfit]
            if len(set(colors)) == 1:
                score += 1.0  # monochromatic is good
            elif self._are_complementary(colors):
                score += 0.7
            else:
                score += 0.3

        # Occasion fit (simple heuristic)
        if occasion:
            tags = set()
            for item in outfit:
                tags.update(getattr(item, "tags", []))
            if occasion.lower() in tags or "casual" in tags:
                score += 0.5

        return score

    def _are_complementary(self, colors: List[str]) -> bool:
        """Simple check if colors complement each other."""
        pairs = {
            ("red", "blue"): True,
            ("blue", "red"): True,
            ("green", "orange"): True,
            ("orange", "green"): True,
            ("yellow", "purple"): True,
            ("purple", "yellow"): True,
        }
        for i in range(len(colors)):
            for j in range(i + 1, len(colors)):
                if (colors[i], colors[j]) in pairs:
                    return True
        return False
