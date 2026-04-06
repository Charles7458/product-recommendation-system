import { useForm } from "react-hook-form";

type FormValues = {
    file: FileList,
    mode: "user" | "product",
    id: number | string
}

const RecommenderForm = (props:{onSubmit:(data:FormValues)=>Promise<void>}) => {
  const { register, handleSubmit, watch } = useForm<FormValues>();

  const mode = watch("mode"); // dynamic UI

  return (
    <form 
      onSubmit={handleSubmit(props.onSubmit)}
      className="space-y-4 border p-4 rounded-lg"
    >
      {/* File Upload */}
      <div>
        <label className="block mb-1">Upload Dataset</label>
        <input 
          type="file" 
          {...register("file", { required: true })} 
        />
      </div>

      {/* Mode Selection */}
      <div>
        <label className="block mb-1">Recommendation Type</label>
        <select {...register("mode", { required: true })}>
          <option value="">Select</option>
          <option value="product">Product-Based</option>
          <option value="user">User-Based</option>
        </select>
      </div>

      {/* Dynamic Selector */}
      {mode && (
        <div>
          <label className="block mb-1">
            Select {mode}
          </label>
          <input
            type="number"
            placeholder={`Enter ${mode} ID`}
            {...register("id", { required: true })}
          />
        </div>
      )}

      <button 
        type="submit"
        className="bg-green-500 text-white px-4 py-2 rounded"
      >
        Get Recommendations
      </button>
    </form>
  );
};

export type {FormValues}
export { RecommenderForm};