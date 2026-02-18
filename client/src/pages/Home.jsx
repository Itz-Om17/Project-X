const Home = () => {
  return (
    <div className="w-full bg-gray-50 dark:bg-gray-900 
                    text-gray-900 dark:text-gray-100">

      {/* Hero Section */}
      <section className="min-h-[90vh] flex flex-col justify-center items-center 
                          text-center px-6">
        <h1 className="text-4xl md:text-6xl font-bold">
          Smarter Preparation.{" "}
          <span className="text-primary">Better Results.</span>
        </h1>

        <p className="mt-6 text-lg max-w-2xl 
                      text-gray-600 dark:text-gray-400">
          SmartPrep helps you prepare efficiently with structured resources,
          smart tests, and progress tracking — all in one place.
        </p>

        <div className="mt-8 flex gap-4">
          <button className="px-6 py-3 bg-primary text-white rounded-xl 
                             hover:opacity-90">
            Get Started
          </button>

          <button className="px-6 py-3 rounded-xl border border-primary 
                             text-primary 
                             hover:bg-primary hover:text-white 
                             transition">
            Explore Features
          </button>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 px-6 bg-white dark:bg-gray-800">
        <h2 className="text-3xl font-bold text-center mb-12">
          Everything You Need to Prepare
        </h2>

        <div className="grid md:grid-cols-4 gap-6 max-w-6xl mx-auto">
          {[
            "Mock Tests",
            "Smart Resources",
            "Blogs & Insights",
            "Progress Analytics",
          ].map((feature) => (
            <div
              key={feature}
              className="p-6 rounded-xl text-center transition
                         border border-gray-200 dark:border-gray-700
                         bg-gray-50 dark:bg-gray-900
                         hover:shadow-lg"
            >
              <h3 className="text-xl font-semibold mb-2">
                {feature}
              </h3>

              <p className="text-sm 
                            text-gray-600 dark:text-gray-400">
                Designed to help you prepare better and faster.
              </p>
            </div>
          ))}
        </div>
      </section>

      {/* Preparation Paths & Roadmaps */}
      <section className="py-20 px-6">
        <h2 className="text-3xl font-bold text-center mb-4">
          Preparation Paths & Roadmaps
        </h2>

        <p className="text-center max-w-3xl mx-auto mb-12
                      text-gray-600 dark:text-gray-400">
          Whether you're preparing for exams, interviews, or career transitions,
          follow structured roadmaps designed to guide you step-by-step.
        </p>

        <div className="grid md:grid-cols-3 gap-6 max-w-6xl mx-auto">
          {[
            {
              title: "Interview Preparation",
              desc: "Structured guidance, mock interviews, and strategy.",
            },
            {
              title: "Exam Roadmaps",
              desc: "Step-by-step plans for prelims, mains, and advanced stages.",
            },
            {
              title: "Career & Strategy Guidance",
              desc: "Make informed decisions with expert-backed paths.",
            },
          ].map((item) => (
            <div
              key={item.title}
              className="p-6 rounded-xl transition
                         border border-gray-200 dark:border-gray-700
                         bg-white dark:bg-gray-800
                         hover:shadow-lg"
            >
              <h3 className="text-xl font-semibold mb-2">
                {item.title}
              </h3>

              <p className="text-sm 
                            text-gray-600 dark:text-gray-400">
                {item.desc}
              </p>

              <button className="mt-4 text-primary font-medium hover:underline">
                Explore →
              </button>
            </div>
          ))}
        </div>
      </section>

    </div>
  );
};

export default Home;
