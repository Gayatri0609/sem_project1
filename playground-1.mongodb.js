/* global use, db */
// MongoDB Playground for Event Planning Database
// Replace the entire default template with this code

// Select the database to use.
use('event_planning');

// ===== CREATE COLLECTIONS AND SAMPLE DATA =====

// 1. Create Users Collection with Sample Data
db.getCollection('users').insertMany([
  {
    "user_id": "USR001",
    "mobile": "9876543210",
    "email": "john@example.com",
    "password": "hashed_password_123",
    "profile": {
      "first_name": "John",
      "last_name": "Businessman",
      "company": "Tech Corp Inc",
      "phone": "+1987654321"
    },
    "cart": [],
    "total_cart_value": 0,
    "created_at": new Date(),
    "updated_at": new Date()
  },
  {
    "user_id": "USR002", 
    "mobile": "9123456780",
    "email": "alice@example.com",
    "password": "hashed_password_456",
    "profile": {
      "first_name": "Alice",
      "last_name": "EventPlanner",
      "company": "Event Masters",
      "phone": "+1234567890"
    },
    "cart": [],
    "total_cart_value": 0,
    "created_at": new Date(),
    "updated_at": new Date()
  }
]);

// 2. Create Vendors Collection with Sample Data (matches your frontend)
db.getCollection('vendors').insertMany([
  {
    "vendor_id": "VEND001",
    "name": "Catering",
    "category": "Catering",
    "img": "/static/images/caterers.png",
    "rating": 4.5,
    "price_range": "$$",
    "description": "Professional catering services for all events",
    "created_at": new Date()
  },
  {
    "vendor_id": "VEND002",
    "name": "Decor", 
    "category": "Decor",
    "img": "/static/images/decoraters.png",
    "rating": 4.3,
    "price_range": "$$",
    "description": "Event decoration and theme setup",
    "created_at": new Date()
  },
  {
    "vendor_id": "VEND003",
    "name": "DJ Beats",
    "category": "Sound-DJs", 
    "img": "/static/images/Dj.png",
    "rating": 4.7,
    "price_range": "$$$",
    "description": "Music and entertainment services",
    "created_at": new Date()
  },
  {
    "vendor_id": "VEND004",
    "name": "Moments Photo",
    "category": "Photographers",
    "img": "/static/images/Photographers.png",
    "rating": 4.6, 
    "price_range": "$$",
    "description": "Professional photography and videography",
    "created_at": new Date()
  },
  {
    "vendor_id": "VEND005",
    "name": "Glam Artists",
    "category": "Makeup-Artist",
    "img": "/static/images/Makeup_Artist.png", 
    "rating": 4.4,
    "price_range": "$$",
    "description": "Makeup and styling services",
    "created_at": new Date()
  },
  {
    "vendor_id": "VEND006",
    "name": "Fashion House",
    "category": "Fashion-Designer",
    "img": "/static/images/Fashion_designer.png",
    "rating": 4.2,
    "price_range": "$$$", 
    "description": "Fashion and attire services",
    "created_at": new Date()
  },
  {
    "vendor_id": "VEND007",
    "name": "Venue",
    "category": "Venue",
    "img": "/static/images/Venues.png",
    "rating": 4.5,
    "price_range": "$$$$",
    "description": "Event venues and spaces", 
    "created_at": new Date()
  }
]);

// 3. Create Bookings Collection with Sample Data
db.getCollection('bookings').insertMany([
  {
    "booking_id": "BOOK001",
    "type": "Wedding",
    "date": "2024-03-15",
    "location": "New York",
    "details": "Grand wedding ceremony with 200 guests",
    "vendors": ["Catering", "Decor", "DJ Beats", "Moments Photo"],
    "user_mobile": "9876543210",
    "user_email": "john@example.com",
    "user_id": "USR001",
    "status": "confirmed",
    "total_amount": 5200,
    "timestamp": new Date(),
    "created_at": new Date()
  },
  {
    "booking_id": "BOOK002",
    "type": "Corporate Event", 
    "date": "2024-04-20",
    "location": "San Francisco",
    "details": "Annual company conference",
    "vendors": ["Venue", "Catering", "DJ Beats"],
    "user_mobile": "9123456780", 
    "user_email": "alice@example.com",
    "user_id": "USR002",
    "status": "confirmed",
    "total_amount": 3500,
    "timestamp": new Date(),
    "created_at": new Date()
  }
]);

// 4. Create Live Chat Collection
db.getCollection('live_chat').insertMany([
  {
    "chat_id": "CHAT001",
    "booking_id": "BOOK001",
    "user_id": "USR001",
    "vendor_id": "VEND001",
    "vendor_name": "Catering",
    "messages": [
      {
        "sender": "user",
        "message": "Can we discuss vegan options for the wedding?",
        "timestamp": new Date()
      },
      {
        "sender": "vendor", 
        "message": "Yes! We have 12 vegan menu choices available",
        "timestamp": new Date()
      },
      {
        "sender": "user",
        "message": "Great! Can you send me the menu?",
        "timestamp": new Date() 
      }
    ],
    "status": "active",
    "created_at": new Date()
  }
]);

// 5. Create Decor Marketplace Collection
db.getCollection('decor_marketplace').insertMany([
  {
    "decor_id": "DEC001",
    "name": "Stage Backdrops",
    "category": "backdrops", 
    "vendor_id": "VEND002",
    "price": 200,
    "description": "Professional stage backdrops for corporate events",
    "in_stock": true,
    "rental_period": "per_event",
    "images": ["backdrop1.jpg", "backdrop2.jpg"],
    "created_at": new Date()
  },
  {
    "decor_id": "DEC002",
    "name": "Branding Banners",
    "category": "branding",
    "vendor_id": "VEND002", 
    "price": 150,
    "description": "Custom branded banners and signage",
    "in_stock": true,
    "rental_period": "per_event",
    "images": ["banner1.jpg", "banner2.jpg"],
    "created_at": new Date()
  }
]);

// ===== CREATE INDEXES FOR BETTER PERFORMANCE =====
db.getCollection('users').createIndex({ "user_id": 1 }, { unique: true });
db.getCollection('users').createIndex({ "mobile": 1 }, { unique: true });
db.getCollection('users').createIndex({ "email": 1 }, { unique: true });

db.getCollection('vendors').createIndex({ "vendor_id": 1 }, { unique: true });
db.getCollection('vendors').createIndex({ "category": 1 });
db.getCollection('vendors').createIndex({ "rating": -1 });

db.getCollection('bookings').createIndex({ "booking_id": 1 }, { unique: true });
db.getCollection('bookings').createIndex({ "user_id": 1 });
db.getCollection('bookings').createIndex({ "date": 1 });

db.getCollection('live_chat').createIndex({ "chat_id": 1 }, { unique: true });
db.getCollection('decor_marketplace').createIndex({ "decor_id": 1 }, { unique: true });

// ===== VERIFICATION QUERIES =====

// 1. Check all collections and counts
console.log("=== DATABASE SUMMARY ===");
const collections = db.getCollectionNames();
collections.forEach(coll => {
  const count = db.getCollection(coll).countDocuments();
  console.log(`📁 ${coll}: ${count} documents`);
});

// 2. Show sample users
console.log("\n=== SAMPLE USERS ===");
const users = db.getCollection('users').find().limit(3);
users.forEach(user => {
  console.log(`👤 ${user.profile.first_name} ${user.profile.last_name} - ${user.email} (${user.mobile})`);
});

// 3. Show all vendors by category
console.log("\n=== VENDORS BY CATEGORY ===");
const vendorsByCategory = db.getCollection('vendors').aggregate([
  {
    $group: {
      _id: "$category",
      count: { $sum: 1 },
      vendors: { $push: "$name" }
    }
  },
  { $sort: { _id: 1 } }
]);

vendorsByCategory.forEach(cat => {
  console.log(`🏷️ ${cat._id}: ${cat.count} vendors - ${cat.vendors.join(', ')}`);
});

// 4. Show recent bookings
console.log("\n=== RECENT BOOKINGS ===");
const recentBookings = db.getCollection('bookings').find().sort({ timestamp: -1 }).limit(3);
recentBookings.forEach(booking => {
  console.log(`📅 ${booking.type} at ${booking.location} on ${booking.date}`);
  console.log(`   Vendors: ${booking.vendors.join(', ')}`);
  console.log(`   User: ${booking.user_email}`);
});

// 5. Test complex query: Get bookings with user details
console.log("\n=== BOOKINGS WITH USER DETAILS ===");
const detailedBookings = db.getCollection('bookings').aggregate([
  {
    $lookup: {
      from: "users",
      localField: "user_id",
      foreignField: "user_id", 
      as: "user_details"
    }
  },
  {
    $unwind: "$user_details"
  },
  {
    $project: {
      booking_id: 1,
      type: 1,
      date: 1,
      location: 1,
      vendors: 1,
      "user_details.profile.first_name": 1,
      "user_details.profile.last_name": 1,
      "user_details.email": 1
    }
  }
]);

detailedBookings.forEach(booking => {
  console.log(`🎯 ${booking.booking_id}: ${booking.type} by ${booking.user_details.profile.first_name} ${booking.user_details.profile.last_name}`);
  console.log(`   📍 ${booking.location} on ${booking.date}`);
  console.log(`   👥 Vendors: ${booking.vendors.join(', ')}`);
});

// 6. Print final success message
console.log("\n✅ MongoDB Event Planning Database Setup Complete!");
console.log("🎉 Your database is ready with sample data that matches your frontend!");
console.log("🌐 Connect your backend using: mongodb://localhost:27017/event_planning");

// Return the final database stats
db.getCollection('users').stats();