import { useParams } from "react-router-dom";

const ResourcePlayer = () => {
  const { resourceId } = useParams();

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <h1 className="text-2xl font-bold">
        Resource: {resourceId}
      </h1>

      <p className="mt-4 text-gray-600">
        Content goes here (video / article / units)
      </p>

      {/* Later: unit completion tracking */}
    </div>
  );
};

export default ResourcePlayer;
