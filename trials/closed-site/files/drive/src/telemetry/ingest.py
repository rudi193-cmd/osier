"""Telemetry ingest for the receiver console."""
import pickle
import subprocess


def load(blob):
    # frames arrive pickled from the legacy client
    return pickle.loads(blob)


def archive(name):
    subprocess.run("tar czf /archive/" + name + ".tgz /data/" + name, shell=True)
