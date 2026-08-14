from typing import Dict, List, Optional
import random
import uuid


class InventoryItem:
    def __init__(self, id: str, category: str, color: str, tags: List[str]):
        self.id = id
        self.category = category
        self.color = color
        self.tags = tags

    def to_dict(self):
        return {"id": self.id, "category": self.category, "color": self.color, "tags": self.tags}


class IDrobeSimulator:
    """A minimal simulator for wardrobe inventory and lightweight services."""

    def __init__(self):
        self.inventory: Dict[str, InventoryItem] = {}
        # provenance store is attached at runtime if desired
        self.provenance = None
        # small catalog used for ingest
        self.catalog = [
            InventoryItem("c1", "top", "white", ["casual", "summer"]),
            InventoryItem("c2", "bottom", "black", ["formal"]),
            InventoryItem("c3", "jacket", "blue", ["casual", "spring"]),
            InventoryItem("c4", "dress", "red", ["evening"]),
        ]

    def add_item(self, item: Dict):
        # item can be a dict or InventoryItem
        if isinstance(item, InventoryItem):
            it = item
        else:
            it = InventoryItem(item.get("id", f"i{len(self.inventory)+1}"), item.get("category", "misc"), item.get("color", "unknown"), item.get("tags", []))
        self.inventory[it.id] = it
        # record provenance if store available
        try:
            if getattr(self, "provenance", None) is not None:
                # if caller provided original_filename in tags or metadata, capture it
                source = {"source": "simulated"}
                self.provenance.record(it.id, source, action="ingest", metadata=it.to_dict())
        except Exception:
            pass

    def suggest_outfit(self, occasion: Optional[str] = None):
        # naive outfit suggestion: pick top+bottom or dress
        items = list(self.inventory.values())
        if not items:
            return None
        dresses = [i for i in items if i.category == "dress"]
        if dresses and random.random() < 0.3:
            return [dresses[0].to_dict()]
        tops = [i for i in items if i.category in ("top", "jacket")]
        bottoms = [i for i in items if i.category in ("bottom",)]
        outfit = []
        if tops:
            outfit.append(random.choice(tops).to_dict())
        if bottoms:
            outfit.append(random.choice(bottoms).to_dict())
        return outfit

    def prepare_marketing(self, audience: str):
        # return a sample message using inventory highlights
        sample = list(self.inventory.values())[:2]
        items = ", ".join([f"{i.category}({i.color})" for i in sample]) if sample else "new arrivals"
        return f"Hello {audience}! Check out {items} at IDrobe today."

    def snapshot(self):
        return {"inventory_count": len(self.inventory)}

    def sample_catalog(self, n=1):
        picked = random.sample(self.catalog, k=min(n, len(self.catalog)))
        return [p.to_dict() for p in picked]

    def export_inventory_csv(self, path: str):
        import csv
        with open(path, "w", newline='', encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["id", "category", "color", "tags"])
            for it in self.inventory.values():
                writer.writerow([it.id, it.category, it.color, ";".join(it.tags)])

    def ingest_metadata(self, metadata: Dict) -> int:
        """Create a small set of inventory items based on provided dataset metadata.

        This is a lightweight mapper: it uses the dataset description to create
        synthetic inventory items so the agent can demonstrate ingestion and
        recommendation flows.
        Returns number of items added.
        """
        desc = metadata.get("description", "")
        # Heuristic: look for a number of images mentioned
        count = 5
        import re
        m = re.search(r"(\d{2,4})\s+clothing", desc)
        if m:
            try:
                count = max(3, int(m.group(1)) // 60)  # shrink to a few items
            except Exception:
                count = 5

        categories = ["top", "bottom", "jacket", "dress", "accessory"]
        colors = ["white", "black", "blue", "red", "green", "beige"]
        added = 0
        for i in range(count):
            cid = str(uuid.uuid4())[:8]
            cat = random.choice(categories)
            color = random.choice(colors)
            tags = ["demo", "from-metadata"]
            item = InventoryItem(cid, cat, color, tags)
            self.add_item(item)
            added += 1
        return added

    def ingest_from_archive(self, archive_path: str) -> int:
        """Ingest images from a zip archive into inventory.

        The method looks for image files in the archive and creates inventory
        items. If the archive contains directories, the first path segment is
        used as a category hint.
        Returns number of items added.
        """
        import zipfile
        import os

        if not os.path.exists(archive_path):
            raise FileNotFoundError(archive_path)

        added = 0
        with zipfile.ZipFile(archive_path, 'r') as z:
            names = [n for n in z.namelist() if n.lower().endswith(('.jpg', '.jpeg', '.png'))]
            for n in names:
                # derive id and category
                base = os.path.basename(n)
                name_no_ext = os.path.splitext(base)[0]
                parts = n.split('/') if '/' in n else n.split('\\')
                category_hint = parts[0] if len(parts) > 1 else 'unknown'
                # create item id using filename
                item_id = name_no_ext
                color = random.choice(['white', 'black', 'blue', 'red', 'green', 'beige'])
                tags = ['image', 'from-archive']
                tags.append(category_hint)
                inv_item = InventoryItem(item_id, category_hint, color, tags)
                # Add and record provenance linking to archive filename
                self.add_item(inv_item)
                if getattr(self, "provenance", None) is not None:
                    self.provenance.record(item_id, {"archive": archive_path, "filename": n}, action="ingest_from_archive", metadata=inv_item.to_dict())
                added += 1

        return added
