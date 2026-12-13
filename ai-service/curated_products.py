"""Curated, structured product catalog for local and fallback AI service use."""

CURATED_PRODUCTS = {
    "iphone 15": {
        "name": "Apple iPhone 15 (128 GB) - Black",
        "category": "Smartphones",
        "brand": "Apple",
        "description": "A 6.1-inch Super Retina XDR iPhone with the A16 Bionic chip, USB-C, and a 48 MP main camera.",
        "highlights": ["A16 Bionic chip", "48 MP main camera", "USB-C", "All-day battery"],
        "image": "https://m.media-amazon.com/images/I/71657TiFeHL._SX679_.jpg",
        "rating": 4.6,
        "reviews_count": 9230,
        "price": 69990,
        "original_price": 79900,
        "price_comparison": [
            {"store": "Amazon", "price": 69990, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=Apple+iPhone+15+128GB", "best": True},
            {"store": "Flipkart", "price": 70999, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=Apple+iPhone+15+128GB", "best": False},
            {"store": "Croma", "price": 79900, "logo": "https://logo.clearbit.com/croma.com", "link": "https://www.croma.com/searchB?q=iphone%2015", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Lowest listed price with strong performance and camera quality.", "score": 9.2},
        "source": "Brand and retailer listing",
        "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "samsung s24 ultra": {
        "name": "Samsung Galaxy S24 Ultra 5G (Titanium Gray, 12 GB, 256 GB)",
        "category": "Smartphones", "brand": "Samsung",
        "description": "Premium Samsung flagship with a 6.8-inch AMOLED display, Snapdragon 8 Gen 3, S Pen, and 200 MP camera.",
        "highlights": ["200 MP camera", "Built-in S Pen", "Snapdragon 8 Gen 3", "6.8-inch AMOLED"],
        "image": "https://m.media-amazon.com/images/I/71CXhVhpM0L._SX679_.jpg", "rating": 4.5, "reviews_count": 7435,
        "price": 119999, "original_price": 134999,
        "price_comparison": [
            {"store": "Amazon", "price": 119999, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=Samsung+Galaxy+S24+Ultra+256GB", "best": True},
            {"store": "Flipkart", "price": 119999, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=Samsung%20Galaxy%20S24%20Ultra", "best": True},
            {"store": "Croma", "price": 129999, "logo": "https://logo.clearbit.com/croma.com", "link": "https://www.croma.com/searchB?q=s24%20ultra", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Flagship specifications with availability and exchange offers.", "score": 9.6},
        "source": "Brand and retailer listing", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "oneplus 12": {
        "name": "OnePlus 12 (Flowy Emerald, 16 GB RAM, 512 GB Storage)", "category": "Smartphones", "brand": "OnePlus",
        "description": "A Snapdragon 8 Gen 3 flagship with a Hasselblad camera system, 100 W charging, and a 5400 mAh battery.",
        "highlights": ["Snapdragon 8 Gen 3", "50 MP Hasselblad camera", "100 W charging", "5400 mAh battery"],
        "image": "https://m.media-amazon.com/images/I/717Qo4MH97L._SX679_.jpg", "rating": 4.4, "reviews_count": 5620,
        "price": 69999, "original_price": 75999,
        "price_comparison": [
            {"store": "Amazon", "price": 69999, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=OnePlus+12+16GB+512GB", "best": True},
            {"store": "Flipkart", "price": 70500, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=OnePlus%2012", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Strong performance and fast charging at the lowest listed price.", "score": 9.1},
        "source": "Brand and retailer listing", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "macbook air m2": {
        "name": "Apple MacBook Air M2 (13.6-inch, 8 GB, 256 GB SSD)", "category": "Laptops", "brand": "Apple",
        "description": "A thin and silent 13.6-inch laptop powered by Apple M2, with Liquid Retina display and up to 18 hours of battery life.",
        "highlights": ["Apple M2", "Liquid Retina display", "Up to 18-hour battery", "MagSafe charging"],
        "image": "https://m.media-amazon.com/images/I/71f5Eu5lJSL._SX679_.jpg", "rating": 4.7, "reviews_count": 5230,
        "price": 86990, "original_price": 114900,
        "price_comparison": [
            {"store": "Amazon", "price": 86990, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=MacBook+Air+M2+256GB", "best": True},
            {"store": "Flipkart", "price": 89990, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=MacBook%20Air%20M2", "best": False},
            {"store": "Croma", "price": 94990, "logo": "https://logo.clearbit.com/croma.com", "link": "https://www.croma.com/searchB?q=macbook%20air%20m2", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Large discount on a portable laptop suited to work and study.", "score": 9.4},
        "source": "Brand and retailer listing", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "sony wh1000xm5": {
        "name": "Sony WH-1000XM5 Wireless Noise-Cancelling Headphones", "category": "Audio", "brand": "Sony",
        "description": "Over-ear wireless headphones with adaptive noise cancellation, high-resolution audio support, and up to 30 hours of battery life.",
        "highlights": ["Adaptive noise cancellation", "30-hour battery", "Multipoint connection", "Hi-Res Audio"],
        "image": "https://m.media-amazon.com/images/I/51SKmu2G9FL._SX679_.jpg", "rating": 4.6, "reviews_count": 8760,
        "price": 26990, "original_price": 34990,
        "price_comparison": [
            {"store": "Amazon", "price": 26990, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=Sony+WH-1000XM5", "best": True},
            {"store": "Flipkart", "price": 27990, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=Sony%20WH-1000XM5", "best": False},
            {"store": "Croma", "price": 29990, "logo": "https://logo.clearbit.com/croma.com", "link": "https://www.croma.com/searchB?q=sony%20xm5", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Premium noise cancellation and long battery life at the lowest listed price.", "score": 9.3},
        "source": "Brand and retailer listing", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "apple watch ultra": {
        "name": "Apple Watch Ultra 2 (49 mm, GPS + Cellular)", "category": "Watches", "brand": "Apple",
        "description": "A rugged titanium smartwatch with 49 mm display, dual-frequency GPS, depth gauge, and extended battery life.",
        "highlights": ["Titanium case", "Dual-frequency GPS", "Water resistance", "Action button"],
        "image": "https://m.media-amazon.com/images/I/71CXhVhpM0L._SX679_.jpg", "rating": 4.7, "reviews_count": 3560,
        "price": 79900, "original_price": 89900,
        "price_comparison": [
            {"store": "Amazon", "price": 79900, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=Apple+Watch+Ultra+2", "best": True},
            {"store": "Flipkart", "price": 82900, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=Apple%20Watch%20Ultra%202", "best": False},
            {"store": "Croma", "price": 89900, "logo": "https://logo.clearbit.com/croma.com", "link": "https://www.croma.com/searchB?q=watch%20ultra%202", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Best listed price for outdoor and fitness-focused smartwatch features.", "score": 9.5},
        "source": "Brand and retailer listing", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "playstation 5": {
        "name": "Sony PlayStation 5 Console (Slim)", "category": "Gaming", "brand": "Sony",
        "description": "A next-generation console with 4K gaming support, high-speed SSD, and the DualSense wireless controller.",
        "highlights": ["4K gaming", "High-speed SSD", "DualSense controller", "Ray tracing"],
        "image": "https://m.media-amazon.com/images/I/51051FiD9UL._SX679_.jpg", "rating": 4.7, "reviews_count": 12450,
        "price": 54990, "original_price": 54990,
        "price_comparison": [
            {"store": "Amazon", "price": 54990, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=PlayStation+5+Slim", "best": True},
            {"store": "Flipkart", "price": 54990, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=PlayStation%205%20Slim", "best": True}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Reliable stock and the standard retail price for the Slim console.", "score": 9.5},
        "source": "Brand and retailer listing", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "nike air jordan": {
        "name": "Nike Air Jordan 1 Red And Black", "category": "Footwear", "brand": "Nike",
        "description": "An iconic high-top basketball sneaker with padded ankle support and the classic Air Jordan 1 silhouette.",
        "highlights": ["High-top silhouette", "Padded ankle", "Rubber outsole", "Leather upper"],
        "image": "https://cdn.dummyjson.com/product-images/mens-shoes/nike-air-jordan-1-red-and-black/thumbnail.webp", "rating": 4.77, "reviews_count": 4560,
        "price": 14999, "original_price": 18999,
        "price_comparison": [
            {"store": "Amazon", "price": 14999, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=Nike+Air+Jordan+1", "best": True},
            {"store": "Flipkart", "price": 15999, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=Nike%20Air%20Jordan%201", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Lower listed price for a classic Jordan model.", "score": 9.0},
        "source": "Retail listing and product catalog", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "puma future rider": {
        "name": "Puma Future Rider Trainers", "category": "Footwear", "brand": "Puma",
        "description": "A lightweight everyday trainer with retro running inspiration, EVA cushioning, and a rubber outsole.",
        "highlights": ["Retro running design", "Lightweight upper", "EVA cushioning", "Rubber outsole"],
        "image": "https://cdn.dummyjson.com/product-images/mens-shoes/puma-future-rider-trainers/thumbnail.webp", "rating": 4.9, "reviews_count": 2340,
        "price": 6999, "original_price": 10999,
        "price_comparison": [
            {"store": "Amazon", "price": 6999, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Amazon_icon.svg", "link": "https://www.amazon.in/s?k=Puma+Future+Rider", "best": True},
            {"store": "Flipkart", "price": 7499, "logo": "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/flipkart-icon.png", "link": "https://www.flipkart.com/search?q=Puma%20Future%20Rider", "best": False}
        ],
        "ai_recommendation": {"store": "Amazon", "reason": "Lowest listed price in the casual sneaker category.", "score": 8.9},
        "source": "Retail listing and product catalog", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Listed prices are reference values; final price may change with offers and availability."
    },
    "rolex datejust": {
        "name": "Rolex Datejust", "category": "Watches", "brand": "Rolex",
        "description": "An iconic Swiss automatic watch with a date window, cyclops lens, Oyster case, and classic bracelet.",
        "highlights": ["Automatic movement", "Date window", "Oyster case", "Water resistance"],
        "image": "https://cdn.dummyjson.com/product-images/mens-watches/rolex-datejust/thumbnail.webp", "rating": 3.66, "reviews_count": 860,
        "price": 899000, "original_price": 925000,
        "price_comparison": [
            {"store": "Official Retailer", "price": 899000, "logo": "https://logo.clearbit.com/rolex.com", "link": "https://www.rolex.com/watches/datejust", "best": True}
        ],
        "ai_recommendation": {"store": "Official Retailer", "reason": "Verify model, bracelet, dial, taxes, and availability with an authorized retailer.", "score": 9.0},
        "source": "Brand reference and retail catalog", "lastUpdated": "2026-12-13",
        "priceDisclaimer": "Luxury watch pricing varies by model, dial, bracelet, taxes, and authorized retailer."
    }
}
