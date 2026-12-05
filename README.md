# To-Do Application – Flask and MongoDB

## 1. Project Overview

This project is a simple To-Do application developed using Python Flask and MongoDB.

The application allows users to submit To-Do items through an HTML form. The backend processes the submitted information and integrates with MongoDB using PyMongo.

## 2. Technologies Used

- Python
- Flask
- MongoDB Atlas
- PyMongo
- HTML
- Git and GitHub
- python-dotenv

## 3. Project Structure

```text
tutedude-devops/
│
├── app.py
├── data.json
├── requirements.txt
├── .gitignore
├── README.md
├── templates/
│   └── todo.html
└── .git/
```

## 4. Application Features

The application contains a To-Do submission form with five fields:

1. Item ID
2. Item UUID
3. Item Hash
4. Item Name
5. Item Description

The form submits information to the Flask backend through the `/submittodoitem` POST route.

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd tutedude-devops
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file:

```bash
touch .env
```

Add your MongoDB connection string:

```env
MONGODB_URI=your_mongodb_connection_string
```

Never upload your `.env` file or expose your database credentials.

### Step 5: Run the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## 6. Git and GitHub Workflow

The following Git operations were performed as part of the assignment.

### Task 1: SSH Authentication and Repository Cloning

- Configured SSH authentication with GitHub.
- Cloned the repository using SSH.
- Verified repository access.

### Task 2: Multiple Commits

Created three separate commits for the To-Do form fields:

| Commit | Description |
|---|---|
| e691961 | Add Item ID field to To-Do form |
| b8c1c4f | Add Item UUID field to To-Do form |
| e4d24b5 | Add Item Hash field to To-Do form |

### Task 3: Soft Reset

Performed `git reset --soft` to move the branch pointer while preserving changes in the staging area.

Verified the operation using:

```bash
git reflog
```

### Task 4: Branch Merge and Conflict Resolution

Created separate branches and modified the JSON file.

Resolved the merge conflict by accepting changes from the `Akash_new` branch.

Resolution commit:

```text
9ec1962 Resolve JSON conflict accepting Akash_new changes
```

### Task 5: Rebase

Performed a Git rebase and verified its successful completion using:

```bash
git reflog
```

The final rebase completion is visible in the reflog.

## 7. Git Verification Commands

Use the following commands to inspect the Git history:

```bash
git branch -a
git log --oneline --graph --decorate --all
git reflog
git status
```

## 8. Security and .gitignore

The `.gitignore` file contains:

```gitignore
.env
venv/
__pycache__/
```

These entries prevent environment credentials, virtual environment files, and Python cache files from being added to Git.

## 9. Screenshots and Evidence

Screenshots documenting the assignment workflow are included in the `screenshots/` directory.

Evidence should cover:

1. SSH authentication and repository cloning.
2. Three separate Git commits.
3. Soft reset operation.
4. Successful rebase.
5. Merge conflict resolution.
6. Application form displaying all five fields.
7. MongoDB integration, if demonstrated.

## 10. Conclusion

This project demonstrates practical experience with Flask, MongoDB integration, Python environment management, Git branching, multiple commits, soft reset, merge conflict resolution, and Git rebase.

The assignment also demonstrates secure handling of database credentials through environment variables and `.gitignore`.

