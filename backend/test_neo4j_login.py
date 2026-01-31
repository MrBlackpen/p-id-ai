from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    "bolt://localhost:7687",
    auth=("neo4j", "pnidroot")
)

with driver.session(database="system") as session:
    session.run("SHOW DATABASES")

print("Connected successfully")
