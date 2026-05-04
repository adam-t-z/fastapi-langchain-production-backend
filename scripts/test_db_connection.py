import sys
import os
from pathlib import Path

# Add project root to path to allow importing app modules
base_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(base_dir))

from app.core.config import settings
import psycopg

def test_connection():
    """Test the PostgreSQL connection using settings from environment variables."""
    print("--- Database Connection Test ---")
    print(f"Environment: {settings.ENVIRONMENT}")
    print(f"Host: {settings.POSTGRES_HOST}")
    print(f"Port: {settings.POSTGRES_PORT}")
    print(f"Database: {settings.POSTGRES_DB}")
    print(f"User: {settings.POSTGRES_USER}")
    print("-------------------------------")

    try:
        # Build connection string
        # Note: We use the components from settings to verify they are loaded correctly
        conn_str = (
            f"postgresql://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}"
            f"@{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
        )
        
        print("Connecting...")
        with psycopg.connect(conn_str, connect_timeout=10) as conn:
            with conn.cursor() as cur:
                # 1. Test basic connectivity
                cur.execute("SELECT version();")
                version = cur.fetchone()
                print(f"✅ Success! Connected to PostgreSQL.")
                print(f"   Version: {version[0]}")
                
                # 2. Test querying the users table
                print("\nChecking 'users' table...")
                try:
                    cur.execute("SELECT COUNT(*) FROM users;")
                    count = cur.fetchone()[0]
                    print(f"✅ Table 'users' exists and is accessible.")
                    print(f"   Current user count: {count}")
                except Exception as table_error:
                    print(f"⚠️  Connected, but could not query 'users' table.")
                    print(f"   Error: {table_error}")
                    print("   (Ensure the table exists in the 'public' schema)")

    except psycopg.OperationalError as e:
        print(f"❌ Connection failed: {e}")
        print("\n--- Troubleshooting Tips ---")
        if "timeout" in str(e).lower() or "connection refused" in str(e).lower():
            print("1. IPv6 vs IPv4: Supabase direct connections use IPv6. If your network ")
            print("   doesn't support IPv6, use the SESSION POOLER host in your .env.")
        print("2. Check for typos in POSTGRES_USER, POSTGRES_PASSWORD, or POSTGRES_HOST.")
        print("3. Ensure your local IP is allowed in Supabase Project Settings > Database > Network Restrictions.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    # You can set the environment by running: APP_ENV=development python scripts/test_db_connection.py
    test_connection()
