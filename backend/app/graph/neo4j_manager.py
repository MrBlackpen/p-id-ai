# backend/app/graph/neo4j_manager.py
from neo4j import GraphDatabase

class Neo4jManager:
    def __init__(self, uri, user, password):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        self.driver.close()

    def run(self, query, database=None, params=None):
        with self.driver.session(database=database) as session:
            result = session.run(query, params or {})
            return result.data()

    def create_database(self, db_name):
        with self.driver.session(database="system") as session:
            session.run(f"CREATE DATABASE `{db_name}` IF NOT EXISTS WAIT")

    def drop_database(self, db_name):
        with self.driver.session(database="system") as session:
            session.run(f"DROP DATABASE `{db_name}` IF EXISTS WAIT")
