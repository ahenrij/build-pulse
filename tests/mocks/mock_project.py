def get_fake_projects():
    return [
        {
            "id": 100001,
            "name": "awesome-project",
            "description": "A cutting-edge project demonstrating advanced features.",
            "default_branch": "main",
            "languages": {
            "Go": 48.2,
            "JavaScript": 33.5,
            "Shell": 18.3
            },
            "star_count": 1342,
            "forks_count": 289,
            "created_at": "2021-08-21T14:12:00Z",
            "last_activity_at": "2025-06-01T11:45:30Z"
        },
        {
            "id": 100002,
            "name": "data-insights",
            "description": "A tool for extracting meaningful insights from large datasets.",
            "default_branch": "dev",
            "languages": {
            "Python": 75.4,
            "SQL": 24.6
            },
            "star_count": 2348,
            "forks_count": 512,
            "created_at": "2020-12-05T09:37:45Z",
            "last_activity_at": "2025-05-28T19:23:15Z"
        },
        {
            "id": 100003,
            "name": "frontend-magic",
            "description": "An experimental UI toolkit for building modern web applications.",
            "default_branch": "main",
            "languages": {
            "TypeScript": 61.0,
            "CSS": 23.8,
            "HTML": 15.2
            },
            "star_count": 890,
            "forks_count": 132,
            "created_at": "2023-01-11T16:20:10Z",
            "last_activity_at": "2025-06-03T08:14:40Z"
        }
    ]

def setup_mock_projects(session):

    fake_projects = get_fake_projects()

    # find_all
    session.query.return_value.offset.return_value.limit.return_value.all.return_value = fake_projects


