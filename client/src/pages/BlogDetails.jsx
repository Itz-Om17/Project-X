import { useParams } from "react-router-dom";

export default function BlogDetails() {
  const { id } = useParams();

  return (
    <div className="min-h-screen px-8 py-12
                    bg-gray-50 dark:bg-gray-900
                    text-gray-900 dark:text-gray-100">
      <div className="max-w-3xl mx-auto">
        <h1 className="text-3xl font-bold mb-4">
          Blog Details Page
        </h1>

        <p className="text-gray-600 dark:text-gray-400">
          Blog ID: <span className="text-primary">{id}</span>
        </p>

        <p className="mt-6">
          This content will come from backend later.
        </p>
      </div>
    </div>
  );
}
