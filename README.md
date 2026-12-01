# CPSC491-02Group8SportsBetting

## Basic running instructions<br>
Step 1 - Make sure both NodeJS and Express are installed locally, once NodeJS is installed, run this command to install express: "npm init -y
npm install express"<br>
Step 2 - Make sure to have all required python libraries installed, you can do this by running the command "pip install -r requirements.txt"<br>
Step 3 - Clone Repo and open Command Line in Repo folder<br>
Step 4 - Run the command "node server.js"<br>
Step 5 - Open the window at "[http:localhost:3000]"<br>
Step 6 - Enjoy!<br>


NBA data ingestion now uses ESPN. See [setup, ID mapping, validation, and limitations](docs/espn_ingestion.md).

Sprint 4 SEC-04 evidence is consolidated in the [CC7.2 interim assessment](docs/sprint4_cc7_2_compliance_assessment.md), including results, PR/CI links, monitoring gaps, and Sprint 5 follow-ups.

## PostgreSQL database setup
1. Navigate on the Internet to https://www.postgresql.org/download/ , choose the installer appropriate for your OS, and download the installation package.
2. Install PostgreSQL using the package, making sure to record the admin password and port that will be used later.
3. Start PostgreSQL service if it hasn't automatically started. This step varies based on OS.
4. If the PostgreSQL binary directory is in the Windows PATH environment variable, run the command "psql -U postgres -h localhost -p 5432 -d postgres". If not, use PostgreSQL's psql location (example: "C:\Program` Files\PostgreSQL\bin\psql -U postgres -h localhost -p baz -d postgres". "baz" is the port specified during PostgreSQL installation.
5. Enter the PostgreSQL admin password selected during installation.
6. Enter command "CREATE DATABASE nba_betting;" (or other appropriate database name for this project).
7. Enter command "\l". The database you created should be listed.
8. Enter command "\q" to exit the PostgreSQL admin console.
9. Change the current working directory in the PowerShell console to the Project Root.
10. Create a text file named ".env" in the Project Root.
11. Make one line "DATABASE_URL=postgresql://foo:bar@localhost:baz/qux", where foo is the username of the PostgreSQL admin (postgres by default), bar is that admin's password, baz is the port used for PostgreSQL(5432 by default), and qux is the database name (nba_betting previously suggested).
12. Make another line "PORT=3000"
13. Save file
14. Enter command "npm run migrate"
15. Populate it with approved NBA demo data or prepared fixtures.
