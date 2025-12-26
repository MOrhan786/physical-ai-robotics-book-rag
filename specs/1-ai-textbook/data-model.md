# Data Model: AI-Native Textbook for Physical AI & Humanoid Robotics

## Phase 1: Entity Design

### User Entity
- **id**: UUID (Primary Key)
- **email**: String (Unique, Validated)
- **name**: String
- **password_hash**: String (Encrypted)
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)
- **background**: JSON (User's technical background)
- **preferences**: JSON (Personalization settings)

### Chapter Entity
- **id**: UUID (Primary Key)
- **title**: String (Chapter title)
- **module**: String (Module identifier: ROS2, GazeboUnity, NVIDIAIsaac, VLA)
- **content**: Text (Full chapter content)
- **word_count**: Integer (For reading time estimates)
- **sections**: JSON (List of section titles)
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)

### Question Entity
- **id**: UUID (Primary Key)
- **user_id**: UUID (Foreign Key to User)
- **chapter_id**: UUID (Foreign Key to Chapter, optional)
- **question_text**: Text (The question asked)
- **created_at**: DateTime (Auto-generated)
- **session_id**: String (To group related questions)

### Response Entity
- **id**: UUID (Primary Key)
- **question_id**: UUID (Foreign Key to Question)
- **response_text**: Text (AI-generated response)
- **sources**: JSON (List of cited chapter sections)
- **created_at**: DateTime (Auto-generated)
- **confidence_score**: Float (0-1 confidence in response)

### UserProgress Entity
- **id**: UUID (Primary Key)
- **user_id**: UUID (Foreign Key to User)
- **chapter_id**: UUID (Foreign Key to Chapter)
- **progress_percentage**: Float (0-100)
- **last_read_section**: String (Last section user read)
- **completed_at**: DateTime (When chapter was completed)
- **created_at**: DateTime (Auto-generated)
- **updated_at**: DateTime (Auto-generated)

### TranslationCache Entity
- **id**: UUID (Primary Key)
- **chapter_id**: UUID (Foreign Key to Chapter)
- **section_id**: String (Specific section identifier)
- **original_content**: Text (Original English content)
- **urdu_content**: Text (Translated Urdu content)
- **created_at**: DateTime (Auto-generated)
- **expires_at**: DateTime (Cache expiration)

## Relationships
- User (1) → (M) UserProgress (one user can have progress for multiple chapters)
- User (1) → (M) Question (one user can ask multiple questions)
- Chapter (1) → (M) Question (one chapter can have multiple related questions)
- Question (1) → (1) Response (one question has one response)
- Chapter (1) → (M) TranslationCache (one chapter can have multiple cached translations)

## Validation Rules
- User email must be unique and properly formatted
- Chapter content must be non-empty
- Progress percentage must be between 0 and 100
- Confidence score must be between 0 and 1
- Background and preferences must be valid JSON

## State Transitions
- UserProgress: [not_started] → [in_progress] → [completed]
- User registration: [pending] → [active]