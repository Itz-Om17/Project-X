import { useEffect, useState } from "react";
import { NavLink } from "react-router-dom";

const categories = ["All", "Article", "Video", "PDF"];

const Resources = () => {
  const [resources, setResources] = useState([]);
  const [activeCategory, setActiveCategory] = useState("All");

  useEffect(() => {
    const fetchResources = async () => {
      const query =
        activeCategory === "All" ? "" : `?type=${activeCategory}`;

      const res = await fetch(`/api/resources${query}`);
      const data = await res.json();
      setResources(data);
    };

    fetchResources();
  }, [activeCategory]);

  return (
    <div className="min-h-screen px-8 py-12
                    bg-gray-50 dark:bg-gray-900
                    text-gray-900 dark:text-gray-100">

      {/* Header */}
      <div className="max-w-6xl mx-auto mb-10">
        <h1 className="text-4xl font-bold mb-2">Resources</h1>
        <p className="text-gray-600 dark:text-gray-400">
          Explore curated study materials, videos, and guides.
        </p>
      </div>

      {/* Categories */}
      <div className="flex gap-4 mb-10 max-w-6xl mx-auto">
        {categories.map((cat) => (
          <button
            key={cat}
            onClick={() => setActiveCategory(cat)}
            className={`px-4 py-2 rounded-full text-sm border transition
              ${
                activeCategory === cat
                  ? "bg-primary text-white border-primary"
                  : "border-gray-300 dark:border-gray-700 hover:border-primary"
              }`}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Resource Cards */}
      <div className="grid md:grid-cols-3 gap-6 max-w-6xl mx-auto">
        {resources.map((res) => (
          <div
            key={res._id}
            className="p-6 rounded-xl transition
                       border border-gray-200 dark:border-gray-700
                       bg-white dark:bg-gray-800
                       hover:shadow-lg"
          >
            <span className="text-xs font-medium text-primary">
              {res.type}
            </span>

            <h3 className="mt-2 text-xl font-semibold">
              {res.title}
            </h3>

            <p className="mt-2 text-sm
                          text-gray-600 dark:text-gray-400">
              {res.description}
            </p>

            <NavLink
              to={`/resources/${res._id}`}
              className="inline-block mt-4 text-primary font-medium hover:underline"
            >
              Start Learning →
            </NavLink>
          </div>
        ))}
      </div>

    </div>
  );
};

export default Resources;
