
module DashDockLayout
using Dash

const resources_path = realpath(joinpath( @__DIR__, "..", "deps"))
const version = "0.0.7"

include("jl/dashdocklayout.jl")
include("jl/dashgridlayout.jl")
include("jl/dashpanelayout.jl")
include("jl/dashsplitlayout.jl")

function __init__()
    DashBase.register_package(
        DashBase.ResourcePkg(
            "dash_dock_layout",
            resources_path,
            version = version,
            [
                DashBase.Resource(
    relative_package_path = "dash_dock_layout.min.js",
    external_url = "https://unpkg.com/dash_dock_layout@0.0.7/dash_dock_layout/dash_dock_layout.min.js",
    dynamic = nothing,
    async = nothing,
    type = :js
),
DashBase.Resource(
    relative_package_path = "dash_dock_layout.min.js.map",
    external_url = "https://unpkg.com/dash_dock_layout@0.0.7/dash_dock_layout/dash_dock_layout.min.js.map",
    dynamic = true,
    async = nothing,
    type = :js
)
            ]
        )

    )
end
end
