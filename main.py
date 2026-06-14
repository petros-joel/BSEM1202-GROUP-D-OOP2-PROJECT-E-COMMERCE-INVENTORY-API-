from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from typing import Optional
from db import engine, get_db, Base, AsyncSessionLocal
from models import User, Product

# Use sha256_crypt instead of bcrypt (no 72 char limit)
pwd_context = CryptContext(schemes=["sha256_crypt"], deprecated="auto")

app = FastAPI(
    title="Apex Wear - Fashion at its Peak",
    description="E-commerce API for premium clothing brand | SDG 8: Decent Work & Economic Growth",
    version="1.0.0",
    contact={"name": "Petros Joel Kamara & Adama Caroline Bangura"},
    license_info={"name": "MIT", "url": "https://opensource.org/licenses/MIT"}
)

# Security
SECRET_KEY = "apex-wear-secret-key-2026-petros-adama-alhaji"
ALGORITHM = "HS256"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=30)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    result = await db.execute(select(User).where(User.username == username))
    user = result.scalar_one_or_none()
    if user is None:
        raise credentials_exception
    return user

async def get_current_admin(current_user: User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Admin privileges required")
    return current_user

@app.on_event("startup")
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database tables created in PostgreSQL!")
    
    # Create default users
    async with AsyncSessionLocal() as db:
        # Check if users exist
        result = await db.execute(select(User).where(User.username == "petros"))
        if not result.scalar_one_or_none():
            admin_user = User(
                username="petros",
                email="petros@apexwear.com",
                hashed_password=get_password_hash("Admin@123"),
                full_name="Petros Joel Kamara",
                is_admin=True
            )
            db.add(admin_user)
            
            adama = User(
                username="adama",
                email="adama@apexwear.com",
                hashed_password=get_password_hash("Adama@123"),
                full_name="Adama Caroline Bangura",
                is_admin=True
            )
            db.add(adama)
            
            alhaji = User(
                username="alhaji",
                email="gm@apexwear.com",
                hashed_password=get_password_hash("GM@123"),
                full_name="Alhaji Baba Mansaray",
                is_admin=False
            )
            db.add(alhaji)
            await db.commit()
            print("✅ Created default users: Petros (admin), Adama (admin), Alhaji (GM)")

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.username == form_data.username))
    user = result.scalar_one_or_none()
    
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/register")
async def register(
    username: str, 
    email: str, 
    password: str, 
    full_name: Optional[str] = None, 
    db: AsyncSession = Depends(get_db)
):
    # Check if username exists
    result = await db.execute(select(User).where(User.username == username))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Check if email exists
    result = await db.execute(select(User).where(User.email == email))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already exists")
    
    hashed = get_password_hash(password)
    new_user = User(
        username=username,
        email=email,
        hashed_password=hashed,
        full_name=full_name
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return {"message": "User created successfully", "user_id": new_user.id, "username": new_user.username}

@app.get("/")
async def root():
    return {
        "company": "Apex Wear",
        "slogan": "Fashion at its Peak",
        "owners": "Petros Joel Kamara & Adama Caroline Bangura",
        "general_manager": "Alhaji Baba Mansaray",
        "sdg_alignment": "SDG 8 - Decent Work and Economic Growth",
        "status": "API running on PostgreSQL",
        "docs": "/docs",
        "login_credentials": {
            "admin": {"username": "petros", "password": "Admin@123"},
            "admin2": {"username": "adama", "password": "Adama@123"},
            "manager": {"username": "alhaji", "password": "GM@123"}
        }
    }

@app.get("/products")
async def get_products(
    skip: int = 0, 
    limit: int = 100, 
    category: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(Product).where(Product.is_active == True)
    if category:
        query = query.where(Product.category == category)
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    products = result.scalars().all()
    return products

@app.get("/products/{product_id}")
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.post("/products")
async def create_product(
    name: str,
    price: float,
    category: str,
    description: Optional[str] = None,
    stock_quantity: int = 0,
    image_url: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    new_product = Product(
        name=name,
        price=price,
        category=category,
        description=description,
        stock_quantity=stock_quantity,
        image_url=image_url
    )
    db.add(new_product)
    await db.commit()
    await db.refresh(new_product)
    return {"message": "Product created successfully", "product": new_product}

@app.put("/products/{product_id}")
async def update_product(
    product_id: int,
    name: Optional[str] = None,
    price: Optional[float] = None,
    category: Optional[str] = None,
    description: Optional[str] = None,
    stock_quantity: Optional[int] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if name is not None:
        product.name = name
    if price is not None:
        product.price = price
    if category is not None:
        product.category = category
    if description is not None:
        product.description = description
    if stock_quantity is not None:
        product.stock_quantity = stock_quantity
    
    await db.commit()
    await db.refresh(product)
    return {"message": "Product updated successfully", "product": product}

@app.delete("/products/{product_id}")
async def delete_product(
    product_id: int, 
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_admin)
):
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    product.is_active = False
    await db.commit()
    return {"message": "Product deactivated successfully"}

@app.get("/users/me")
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "full_name": current_user.full_name,
        "is_admin": current_user.is_admin
    }
if __name__ == "__main__":
    import uvicorn
    import webbrowser
    import threading
    
    def open_browser():
        webbrowser.open("http://localhost:8000/docs")
    
    # Open browser after server starts
    threading.Timer(1.5, open_browser).start()
    
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)