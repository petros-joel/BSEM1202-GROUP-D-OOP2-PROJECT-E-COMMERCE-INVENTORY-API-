import asyncio
from sqlalchemy import text
from db import engine

async def verify_postgres():
    print("🔍 Testing PostgreSQL connection for Apex Wear...")
    print(f"📊 Password: 160407 (your pgAdmin password)")
    
    try:
        async with engine.connect() as conn:
            # Test 1: Get PostgreSQL version
            result = await conn.execute(text("SELECT version();"))
            version = result.fetchone()
            print(f"✅ PostgreSQL Version: {version[0][:60]}...")
            
            # Test 2: Check current database
            result = await conn.execute(text("SELECT current_database();"))
            db_name = result.fetchone()
            print(f"✅ Connected to database: {db_name[0]}")
            
            # Test 3: Check PostgreSQL user
            result = await conn.execute(text("SELECT current_user;"))
            user = result.fetchone()
            print(f"✅ Connected as user: {user[0]}")
            
            print("\n🎉 PostgreSQL is ready for Apex Wear!")
            return True
            
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\n💡 Troubleshooting:")
        print("1. Make sure PostgreSQL is running")
        print("2. Check password '160407' is correct")
        print("3. Verify database 'apexwear' exists in pgAdmin")
        return False
    finally:
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(verify_postgres())