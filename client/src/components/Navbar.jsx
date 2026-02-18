import { NavLink } from "react-router-dom";
import { useTheme } from "../context/ThemeContext";

const Navbar = () => {
  const { theme, toggleTheme } = useTheme();

  const linkClasses = ({ isActive }) =>
    `transition font-medium
     ${
       isActive
         ? "text-primary border-b-2 border-primary"
         : "hover:text-primary"
     }`;

  return (
    <nav className="flex justify-between items-center px-8 py-4 border-b
                    bg-white dark:bg-gray-900
                    text-gray-900 dark:text-gray-100">

      <h1 className="text-xl font-bold text-primary">SmartPrep</h1>

      <div className="flex gap-6 items-center">
        <NavLink to="/" className={linkClasses}>
          Home
        </NavLink>

        <NavLink to="/dashboard" className={linkClasses}>
          Dashboard
        </NavLink>

        <NavLink to="/resources" className={linkClasses}>
          Resources
        </NavLink>

        <NavLink to="/blog" className={linkClasses}>
          Blog
        </NavLink>
        <NavLink
          to="/upload-resource"
          className="px-4 py-2 rounded-lg text-sm font-medium
                     bg-primary text-white hover:opacity-90"
        >
          Upload Resource
        </NavLink>
        <button
          onClick={toggleTheme}
          className="ml-4 px-3 py-1 rounded-lg border
                     hover:bg-gray-100 dark:hover:bg-gray-800"
        >
          {theme === "dark" ? "☀️" : "🌙"}
        </button>
      </div>
    </nav>
  );
};

export default Navbar;
