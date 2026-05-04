# ER Diagram

## Domain Model

```mermaid
erDiagram
    users ||--|| user_profiles : has
    users ||--o{ search_history : makes
    users ||--o{ product_events : emits

    user_profiles ||--o{ profile_allergens : includes
    allergens ||--o{ profile_allergens : selected_by

    user_profiles ||--o{ profile_dietary_preferences : includes
    dietary_preferences ||--o{ profile_dietary_preferences : selected_by

    restaurants ||--o{ dishes : offers
    dishes ||--o{ dish_allergens : contains
    allergens ||--o{ dish_allergens : marks
```

## Tables

| Table | Purpose |
| --- | --- |
| `users` | User identity from local API, Tilda, or another external source. |
| `user_profiles` | Allergy, diet, and free-text preference profile for one user. |
| `allergens` | Controlled allergen dictionary, including EU allergen codes. |
| `dietary_preferences` | Controlled diet dictionary, for example vegetarian, vegan, keto, halal. |
| `profile_allergens` | Many-to-many link between profiles and excluded allergens. |
| `profile_dietary_preferences` | Many-to-many link between profiles and dietary preferences. |
| `restaurants` | Food vendors and restaurants available in the catalog. |
| `dishes` | Menu items, descriptions, active flag, allergen confidence, and pgvector embedding. |
| `dish_allergens` | Many-to-many link between dishes and detected allergens. |
| `search_history` | User queries and result counts for personalization and diagnostics. |
| `product_events` | Lightweight event log for demo interactions, Tilda webhooks, and mock orders. |
| `knowledge_items` | Small internal knowledge base for explanations, policies, and demo content. |

## Key Relationships

- `users.id` -> `user_profiles.user_id` is one-to-one with cascade delete.
- `users.id` -> `search_history.user_id` is one-to-many with cascade delete.
- `users.id` -> `product_events.user_id` is optional and uses `ON DELETE SET NULL`.
- `restaurants.id` -> `dishes.restaurant_id` is one-to-many with cascade delete.
- `profile_allergens`, `profile_dietary_preferences`, and `dish_allergens` are join tables with composite primary keys.

## Search And Safety Fields

- `dishes.embedding vector(1536)` stores `text-embedding-3-small` vectors for semantic retrieval.
- `dishes.allergen_confidence` stores parser confidence for allergen extraction.
- `dishes.is_active` and `restaurants.is_active` keep inactive catalog records out of normal search flows.
- `search_history.result_count` helps track empty or low-quality search responses.

## Indexes

- User lookup: `idx_users_email`, `idx_users_external_id`.
- Dictionary lookup: `idx_allergens_code`, `idx_dietary_preferences_code`.
- Dish lookup: `idx_dishes_name`, `idx_dishes_restaurant_id`.
- History and events: `idx_search_history_user_created`, `idx_product_events_name_created`, `idx_product_events_user_created`.
- Knowledge base: `idx_knowledge_scope`, `idx_knowledge_scope_key`.
- Production vector search can enable `idx_dishes_embedding_ivfflat` after catalog data is loaded.
