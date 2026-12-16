# Release checklist

## 1. Set up locally

- [ ] Open the project from the workspace root in PowerShell. `Set-Location .\pdf-mcp-server`
- [ ] Create the virtual environment. `python -m venv .venv`
- [ ] Install the project and development dependencies. `.\.venv\Scripts\python.exe -m pip install -e ".[dev]"`
- [ ] Run the tests. `.\.venv\Scripts\python.exe -m pytest -q`

## 2. Push to GitHub

- [ ] Install GitHub CLI. `winget install --id GitHub.cli --exact`
- [ ] Open a new PowerShell window in the project root and sign in to GitHub over HTTPS. `gh auth login --hostname github.com --git-protocol https --web`
- [ ] Initialize the repository. `git init -b main`
- [ ] Commit the project. `git add -- .gitignore README.md pdf_mcp_server.py plan.md pyproject.toml test_server.py; git commit -m "Add PDF MCP server"`
- [ ] Create the public repository and push your commit. `gh repo create pdf-mcp-server --public --source . --remote origin --push`
- [ ] Open your public project page. `gh repo view --web`

## 3. Publish to PyPI

- [ ] Check that the distribution name is available. <https://pypi.org/project/pdf-text-search-mcp/>
- [ ] Sign in to PyPI and create an account-scoped API token for the first upload. <https://pypi.org/manage/account/token/>
- [ ] Build the wheel and source distribution. `.\.venv\Scripts\python.exe -m build`
- [ ] Validate both distributions. `.\.venv\Scripts\python.exe -m twine check dist/*`
- [ ] Upload both distributions and paste your PyPI API token at the password prompt. `.\.venv\Scripts\python.exe -m twine upload --username __token__ dist/*`
- [ ] Open the published PyPI listing. <https://pypi.org/project/pdf-text-search-mcp/>

## 4. Submit to awesome-mcp-servers

- [ ] Read the contribution rules. <https://github.com/punkpeye/awesome-mcp-servers/blob/main/CONTRIBUTING.md>
- [ ] Select **Add MCP Server** and submit your public GitHub repository URL. <https://glama.ai/mcp/servers>
- [ ] Copy the approved Glama listing URL and run this command to add its backlink to your project README. `$glamaUrl = Read-Host "Paste your Glama listing URL"; Add-Content -LiteralPath README.md -Value @("", "## Glama listing", "", "[View pdf-mcp-server on Glama]($glamaUrl)")`
- [ ] Commit and push the Glama backlink. `git add -- README.md; git commit -m "Link to Glama listing"; git push`
- [ ] Capture your GitHub login and project URL and generate an entry with the Glama badge. `$githubLogin = gh api user --jq .login; $repoUrl = gh repo view --json url --jq .url; $badgeUrl = $glamaUrl.TrimEnd('/') + '/badges/score.svg'; Set-Clipboard "- [$githubLogin/pdf-mcp-server]($repoUrl) [![Glama MCP server]($badgeUrl)]($glamaUrl) 🐍 🏠 🍎 🪟 🐧 - Read local PDFs as Markdown and search pages by phrase frequency."`
- [ ] Fork and clone the directory beside the project. `Set-Location ..; gh repo fork punkpeye/awesome-mcp-servers --clone`
- [ ] Open the fork and create a submission branch. `Set-Location .\awesome-mcp-servers; git switch -c add-pdf-mcp-server`
- [ ] Paste the prepared entry in alphabetical order under **File Systems** and save. `notepad README.md`
- [ ] Commit and push the submission branch to your fork. `git add -- README.md; git commit -m "Add pdf-mcp-server"; git push -u origin add-pdf-mcp-server`
- [ ] Open the pull request with the Glama backlink location in its description. `gh pr create --repo punkpeye/awesome-mcp-servers --base main --head "${githubLogin}:add-pdf-mcp-server" --title "Add pdf-mcp-server" --body "Adds a local PDF reader and search server; the project README links to its Glama listing at $glamaUrl."`

## 5. Post on Reddit and Hacker News

- [ ] Review the r/mcp community rules. <https://www.reddit.com/r/mcp/about/rules>
- [ ] Publish an r/mcp text post with the GitHub URL and an example of reading or searching a PDF. <https://www.reddit.com/r/mcp/submit>
- [ ] Read the Show HN guidelines. <https://news.ycombinator.com/showhn.html>
- [ ] Submit the GitHub URL on Hacker News with the title **Show HN: pdf-mcp-server – Read and search local PDFs via MCP**. <https://news.ycombinator.com/submit>
