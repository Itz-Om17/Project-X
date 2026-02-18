import { NavLink } from "react-router-dom";

const blogs = [
  {
    id: "1",
    title: "How to Prepare Smartly for Exams",
    excerpt:
      "Learn proven strategies to study effectively without burning out.",
    category: "Preparation",
    readTime: "5 min read",
    date: "Jan 2026",
  },
  {
    id: "2",
    title: "React vs Angular: What to Choose?",
    excerpt:
      "A practical comparison to help you choose the right frontend framework.",
    category: "Frontend",
    readTime: "7 min read",
    date: "Jan 2026",
  },
  {
    id: "3",
    title: "Avoid These 5 Common Study Mistakes",
    excerpt:
      "Small mistakes that cost you big results—and how to fix them.",
    category: "Productivity",
    readTime: "4 min read",
    date: "Feb 2026",
  },
];

export default function Blog() {
  return (
    <div className="min-h-screen px-8 py-12
                    bg-gray-50 dark:bg-gray-900
                    text-gray-900 dark:text-gray-100">

      {/* Header */}
      <div className="max-w-6xl mx-auto mb-12">
        <h1 className="text-4xl font-bold mb-3">SmartPrep Blog</h1>
        <p className="text-gray-600 dark:text-gray-400">
          Insights, strategies, and stories to help you prepare smarter.
        </p>
      </div>

      {/* Blog Cards */}
      <div className="grid md:grid-cols-3 gap-6 max-w-6xl mx-auto">
        {blogs.map((blog) => (
          <NavLink
            to={`/blog/${blog.id}`}
            key={blog.id}
            className="group"
          >
            <div
              className="h-full p-6 rounded-xl transition
                         border border-gray-200 dark:border-gray-700
                         bg-white dark:bg-gray-800
                         hover:shadow-xl"
            >
              <span className="text-sm font-medium text-primary">
                {blog.category}
              </span>

              <h3 className="mt-2 text-xl font-semibold
                             group-hover:text-primary transition">
                {blog.title}
              </h3>

              <p className="mt-3 text-sm
                            text-gray-600 dark:text-gray-400">
                {blog.excerpt}
              </p>

              <div className="mt-6 flex justify-between text-xs
                              text-gray-500 dark:text-gray-400">
                <span>{blog.readTime}</span>
                <span>{blog.date}</span>
              </div>
            </div>
          </NavLink>
        ))}
      </div>
    </div>
  );
}
