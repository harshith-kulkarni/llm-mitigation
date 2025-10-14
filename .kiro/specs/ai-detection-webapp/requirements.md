# Requirements Document

## Introduction

This project involves building a comprehensive web application for AI Detection services that allows users to sign up, authenticate with unique access tokens, run AI detection models (text, image, video), and view analytics dashboards. The system will integrate with the existing AI detection API and provide a user-friendly interface for accessing these services.

## Requirements

### Requirement 1: User Authentication System

**User Story:** As a new user, I want to sign up with my email, password, and name, so that I can get a unique access token to use the AI detection services.

#### Acceptance Criteria

1. WHEN a user visits the signup page THEN the system SHALL display fields for email, password, and name
2. WHEN a user submits valid signup information THEN the system SHALL generate a unique access token
3. WHEN an access token is generated THEN the system SHALL display it to the user with copy functionality
4. WHEN user data is submitted THEN the system SHALL store email, password (hashed), name, and access token in MongoDB
5. IF email already exists THEN the system SHALL show an error message

### Requirement 2: User Login System

**User Story:** As a registered user, I want to login with my email/name and password, so that I can access the AI detection services.

#### Acceptance Criteria

1. WHEN a user visits the login page THEN the system SHALL display fields for email/name and password
2. WHEN valid credentials are provided THEN the system SHALL authenticate the user
3. WHEN authentication succeeds THEN the system SHALL redirect to the dashboard
4. IF credentials are invalid THEN the system SHALL show an error message
5. WHEN user logs in THEN the system SHALL maintain session state

### Requirement 3: Access Token Validation

**User Story:** As a logged-in user, I want to enter my access token before running models, so that the system can verify my authorization.

#### Acceptance Criteria

1. WHEN a user tries to run models THEN the system SHALL prompt for access token
2. WHEN access token is entered THEN the system SHALL validate it against the user's stored token
3. IF token matches the user's email THEN the system SHALL allow model execution
4. IF token is invalid THEN the system SHALL show "You could not run the models, invalid access token" notification
5. WHEN token validation fails THEN the system SHALL prevent model access

### Requirement 4: AI Model Integration

**User Story:** As an authenticated user with valid access token, I want to run AI detection models on my content, so that I can determine if it's AI-generated or human-made.

#### Acceptance Criteria

1. WHEN access token is validated THEN the system SHALL display model selection interface
2. WHEN user selects text detection THEN the system SHALL provide text input field
3. WHEN user selects image detection THEN the system SHALL provide image upload functionality
4. WHEN user selects video detection THEN the system SHALL provide video upload functionality
5. WHEN model runs THEN the system SHALL call the ngrok API endpoint
6. WHEN results are received THEN the system SHALL display them to the user
7. WHEN model execution completes THEN the system SHALL store results in MongoDB

### Requirement 5: Dashboard Analytics

**User Story:** As a user, I want to view analytics of my AI detection results, so that I can see the percentage breakdown of AI vs human content I've analyzed.

#### Acceptance Criteria

1. WHEN user accesses dashboard THEN the system SHALL display pie chart of AI vs Human percentages
2. WHEN calculating percentages THEN the system SHALL use all stored results for that user
3. WHEN no data exists THEN the system SHALL show "No data available" message
4. WHEN data updates THEN the system SHALL refresh the analytics automatically
5. WHEN displaying charts THEN the system SHALL show clear labels and percentages

### Requirement 6: Information and Links Section

**User Story:** As a user, I want to access information about the models and GitHub repository, so that I can understand the technology and access the source code.

#### Acceptance Criteria

1. WHEN user visits links section THEN the system SHALL display GitHub repository link
2. WHEN user visits tech section THEN the system SHALL show technology stack information
3. WHEN user visits models section THEN the system SHALL display model usage code examples
4. WHEN links are clicked THEN the system SHALL open them in new tabs
5. WHEN code examples are shown THEN the system SHALL provide copy functionality

### Requirement 7: Data Storage and Management

**User Story:** As the system, I want to store user data and results efficiently, so that analytics and authentication work properly.

#### Acceptance Criteria

1. WHEN user signs up THEN the system SHALL create user document in MongoDB users collection
2. WHEN model runs THEN the system SHALL store result in MongoDB data collection
3. WHEN storing passwords THEN the system SHALL hash them securely
4. WHEN storing results THEN the system SHALL link them to user email/ID
5. WHEN querying data THEN the system SHALL filter by user for privacy

### Requirement 8: Deployment and API Integration

**User Story:** As a developer, I want the application deployed on Streamlit with ngrok API integration, so that users can access it publicly.

#### Acceptance Criteria

1. WHEN application starts THEN the system SHALL connect to MongoDB database
2. WHEN models are called THEN the system SHALL use ngrok API endpoints
3. WHEN deployed on Streamlit THEN the system SHALL be publicly accessible
4. WHEN API calls are made THEN the system SHALL handle errors gracefully
5. WHEN ngrok URL changes THEN the system SHALL be configurable for new endpoints