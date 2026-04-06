import { useState } from "react";
import type { UseFormRegister } from "react-hook-form";

type Props = {
  register: UseFormRegister<any>;
  name: string;
};

const FileInput = ({ register, name }: Props) => {
  const [fileName, setFileName] = useState("No file chosen");

  return (
    <div className="w-full max-w-md my-10 mx-auto">
      <label className="block font-medium mb-1">
        {name}
      </label>

      <div className="flex items-center border rounded-lg overflow-hidden">
        
        {/* File name display */}
        <div className="flex-1 px-3 py-2 text-sm text-gray-600 truncate bg-gray-50">
          {fileName}
        </div>

        {/* Hidden actual input */}
        <label className="bg-gray-600 text-white px-4 py-2 cursor-pointer hover:bg-gray-800 transition">
          Choose File
          <input
            type="file"
            className="hidden"
            {...register(name)}
            onChange={(e) => {
              const file = e.target.files?.[0];
              setFileName(file ? file.name : "No file chosen");
            }}
          />
        </label>
      </div>
    </div>
  );
};

export default FileInput;